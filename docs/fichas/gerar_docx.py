"""Converte o caderno de dinâmicas (Markdown) em .docx com python-docx.

Uso (na raiz do repositório):
  pip install python-docx
  python docs/fichas/gerar_docx.py docs/fichas/caderno-de-dinamicas-preenchido.md docs/fichas/Caderno_de_Dinamicas_AvaliaMed.docx
"""
import re
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROXO = RGBColor(0x4A, 0x0E, 0x4E)
MAGENTA = RGBColor(0xB0, 0x1E, 0x8A)
CINZA = RGBColor(0x55, 0x55, 0x55)
FONTE = "Calibri"

INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|<https?://[^>]+>)")


def sombrear(cell_or_par, cor):
    alvo = cell_or_par._tc.get_or_add_tcPr() if hasattr(cell_or_par, "_tc") else cell_or_par._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), cor)
    alvo.append(shd)


def runs(par, texto, tamanho=None, cor=None, negrito=False, italico=False):
    for parte in INLINE.split(texto):
        if not parte:
            continue
        b, i, mono = negrito, italico, False
        if parte.startswith("**") and parte.endswith("**"):
            parte, b = parte[2:-2], True
        elif parte.startswith("`") and parte.endswith("`"):
            parte, mono = parte[1:-1], True
        elif parte.startswith("<http") and parte.endswith(">"):
            parte = parte[1:-1]
        elif parte.startswith("*") and parte.endswith("*") and len(parte) > 2:
            parte, i = parte[1:-1], True
        r = par.add_run(parte)
        r.bold, r.italic = b, i
        if mono:
            r.font.name = "Consolas"
            r.font.size = Pt((tamanho or 10.5) - 1)
            r.font.color.rgb = RGBColor(0x6A, 0x1B, 0x5F)
        elif tamanho:
            r.font.size = Pt(tamanho)
        if cor and not mono:
            r.font.color.rgb = cor
    return par


def celulas(linha):
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def tabela(doc, linhas, largura_util_cm):
    cab = celulas(linhas[0])
    corpo = [celulas(l) for l in linhas[2:]]
    n = len(cab)
    # largura proporcional ao maior texto de cada coluna (mín. 1,6 cm)
    pesos = []
    for j in range(n):
        textos = [cab[j]] + [r[j] if j < len(r) else "" for r in corpo]
        tam = max(len(x) for x in textos)
        palavra = max((len(w) for x in textos for w in re.sub(r"[`*]", "", x).split()), default=1)
        pesos.append(max(min(tam, 50), min(palavra * 2.0, 30), 4))
    total = sum(pesos)
    larguras = [max(0.9, largura_util_cm * p / total) for p in pesos]
    escala = largura_util_cm / sum(larguras)
    larguras = [w * escala for w in larguras]

    t = doc.add_table(rows=1 + len(corpo), cols=n)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    # Word usa a grade (w:tblGrid) e o layout fixo; sem isso as larguras das células são ignoradas.
    tblPr = t._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for j, col in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):
        col.set(qn("w:w"), str(int(Cm(larguras[j]).twips)))
    for i, linha in enumerate([cab] + corpo):
        for j in range(n):
            cel = t.cell(i, j)
            cel.width = Cm(larguras[j])
            p = cel.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            texto = linha[j] if j < len(linha) else ""
            if i == 0:
                sombrear(cel, "4A0E4E")
                runs(p, texto, 9.5, RGBColor(0xFF, 0xFF, 0xFF), negrito=True)
            else:
                if i % 2 == 0:
                    sombrear(cel, "F7F0F7")
                runs(p, texto, 9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def converter(md_path, docx_path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.orientation = WD_ORIENT.PORTRAIT
    for m in ("left_margin", "right_margin"):
        setattr(sec, m, Cm(2))
    sec.top_margin, sec.bottom_margin = Cm(2), Cm(1.8)
    util = 21 - 4

    normal = doc.styles["Normal"]
    normal.font.name = FONTE
    normal.font.size = Pt(10.5)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONTE)
    normal.paragraph_format.space_after = Pt(4)
    for nome, tam, cor in (("Title", 24, ROXO), ("Heading 1", 18, ROXO), ("Heading 2", 13, MAGENTA)):
        st = doc.styles[nome]
        st.font.name, st.font.size, st.font.bold = FONTE, Pt(tam), True
        st.font.color.rgb = cor
        st.paragraph_format.space_before = Pt(10)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True

    # rodapé
    rp = sec.footer.paragraphs[0]
    runs(rp, "CEUB · Engenharia de Software · Caderno de Dinâmicas — AvaliaMed (Opção B) · Rafael Muniz Braga", 8, CINZA)

    linhas = open(md_path, encoding="utf-8").read().splitlines()
    i, primeira_ficha = 0, True
    while i < len(linhas):
        l = linhas[i]
        s = l.strip()
        if s.startswith("|"):
            bloco = []
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                bloco.append(linhas[i])
                i += 1
            tabela(doc, bloco, util)
            continue
        if s.startswith("# "):
            p = doc.add_paragraph(style="Title")
            runs(p, s[2:])
            sub = doc.add_paragraph()
            runs(sub, "Engenharia de Software · Ciência da Computação · Turma B · 2026/2 · CEUB", 10, CINZA, italico=True)
        elif s.startswith("## "):
            titulo = s[3:]
            p = doc.add_paragraph(style="Heading 1")
            p.paragraph_format.page_break_before = not primeira_ficha
            primeira_ficha = False
            runs(p, titulo)
            # linha decorativa
            pPr = p._p.get_or_add_pPr()
            bdr = OxmlElement("w:pBdr")
            bot = OxmlElement("w:bottom")
            for k, v in (("w:val", "single"), ("w:sz", "8"), ("w:space", "2"), ("w:color", "4A0E4E")):
                bot.set(qn(k), v)
            bdr.append(bot)
            pPr.append(bdr)
        elif s == "---":
            pass
        elif s.startswith("> "):
            p = doc.add_paragraph()
            sombrear(p, "F7F0F7")
            runs(p, s[2:], 10, ROXO, italico=True)
        elif s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet") if not s[2:].startswith(("☒", "☐")) else doc.add_paragraph()
            if s[2:].startswith(("☒", "☐")):
                p.paragraph_format.left_indent = Cm(0.6)
                p.paragraph_format.space_after = Pt(2)
            runs(p, s[2:])
        elif s.startswith("*Referência") or (s.startswith("*") and s.endswith("*") and not s.startswith("**")):
            p = doc.add_paragraph()
            runs(p, s.strip("*"), 9, CINZA, italico=True)
        elif s:
            p = doc.add_paragraph()
            runs(p, s)
        i += 1
    doc.save(docx_path)


if __name__ == "__main__":
    converter(sys.argv[1], sys.argv[2])
    print("Gerado:", sys.argv[2])
