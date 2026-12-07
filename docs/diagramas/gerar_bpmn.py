"""Gera docs/diagramas/processo-avaliacao.bpmn (BPMN 2.0 com diagrama).

O arquivo abre no Bizagi Modeler (Importar > BPMN), no Camunda Modeler e em https://demo.bpmn.io.
Executar: python docs/diagramas/gerar_bpmn.py
"""
from pathlib import Path

LANES = {  # nome: (y, altura)
    "Paciente": (0, 220),
    "Sistema AvaliaMed": (220, 200),
    "Administrador": (420, 180),
}
POOL_X, POOL_W = 0, 1760

# id: (tipo, nome, lane, x_centro, y_centro)
NOS = {
    "Inicio": ("startEvent", "Paciente quer avaliar um médico", "Paciente", 90, 130),
    "Buscar": ("userTask", "Buscar médico por nome, especialidade ou cidade", "Paciente", 210, 130),
    "Perfil": ("userTask", "Abrir perfil do médico", "Paciente", 360, 130),
    "GwLogado": ("exclusiveGateway", "Está autenticado?", "Paciente", 490, 130),
    "Login": ("userTask", "Entrar ou criar conta", "Paciente", 600, 60),
    "Preencher": ("userTask", "Preencher notas (1-5) e comentário", "Paciente", 740, 130),
    "Validar": ("serviceTask", "Validar notas e tamanho do comentário", "Sistema AvaliaMed", 740, 320),
    "GwValido": ("exclusiveGateway", "Dados válidos?", "Sistema AvaliaMed", 880, 320),
    "GwOfensivo": ("exclusiveGateway", "Contém termo ofensivo?", "Sistema AvaliaMed", 1000, 320),
    "Pendente": ("serviceTask", "Registrar como pendente", "Sistema AvaliaMed", 1120, 320),
    "Moderar": ("userTask", "Moderar avaliação", "Administrador", 1120, 510),
    "GwAprovar": ("exclusiveGateway", "Aprovar?", "Administrador", 1270, 510),
    "FimRejeitada": ("endEvent", "Avaliação rejeitada", "Administrador", 1390, 510),
    "Publicar": ("serviceTask", "Publicar avaliação", "Sistema AvaliaMed", 1400, 320),
    "Recalcular": ("serviceTask", "Recalcular média do médico", "Sistema AvaliaMed", 1550, 320),
    "FimPublicada": ("endEvent", "Avaliação publicada", "Sistema AvaliaMed", 1680, 320),
}
TAM = {"startEvent": (36, 36), "endEvent": (36, 36), "exclusiveGateway": (50, 50)}

# id, origem, destino, rótulo, pontos intermediários
FLUXOS = [
    ("f1", "Inicio", "Buscar", "", []),
    ("f2", "Buscar", "Perfil", "", []),
    ("f3", "Perfil", "GwLogado", "", []),
    ("f4", "GwLogado", "Login", "Não", [(490, 60)]),
    ("f5", "GwLogado", "Preencher", "Sim", []),
    ("f6", "Login", "Preencher", "", [(740, 60)]),
    ("f7", "Preencher", "Validar", "", []),
    ("f8", "Validar", "GwValido", "", []),
    ("f9", "GwValido", "Preencher", "Não", [(880, 130)]),
    ("f10", "GwValido", "GwOfensivo", "Sim", []),
    ("f11", "GwOfensivo", "Pendente", "Sim", []),
    ("f12", "GwOfensivo", "Publicar", "Não", [(1000, 250), (1400, 250)]),
    ("f13", "Pendente", "Moderar", "", []),
    ("f14", "Moderar", "GwAprovar", "", []),
    ("f15", "GwAprovar", "FimRejeitada", "Rejeitar", []),
    ("f16", "GwAprovar", "Publicar", "Aprovar", [(1270, 400), (1400, 400)]),
    ("f17", "Publicar", "Recalcular", "", []),
    ("f18", "Recalcular", "FimPublicada", "", []),
]


def caixa(no):
    tipo, _, _, cx, cy = NOS[no]
    w, h = TAM.get(tipo, (110, 70))
    return cx - w / 2, cy - h / 2, w, h


def borda(no, alvo):
    """Ponto na borda do nó na direção de `alvo` (aproximação ortogonal)."""
    x, y, w, h = caixa(no)
    cx, cy = x + w / 2, y + h / 2
    tx, ty = alvo
    if abs(tx - cx) >= abs(ty - cy):
        return (x + w if tx > cx else x, cy)
    return (cx, y + h if ty > cy else y)


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def gerar() -> str:
    proc, di = [], []
    lanes_xml = []
    for nome, (y, h) in LANES.items():
        lid = "Lane_" + "".join(c for c in nome if c.isalnum())
        refs = "".join(f"<bpmn:flowNodeRef>{n}</bpmn:flowNodeRef>" for n, v in NOS.items() if v[2] == nome)
        lanes_xml.append(f'<bpmn:lane id="{lid}" name="{esc(nome)}">{refs}</bpmn:lane>')
        di.append(
            f'<bpmndi:BPMNShape id="{lid}_di" bpmnElement="{lid}" isHorizontal="true">'
            f'<dc:Bounds x="{POOL_X + 30}" y="{y}" width="{POOL_W - 30}" height="{h}"/></bpmndi:BPMNShape>'
        )
    proc.append(f'<bpmn:laneSet id="LaneSet_1">{"".join(lanes_xml)}</bpmn:laneSet>')

    entradas = {n: [] for n in NOS}
    saidas = {n: [] for n in NOS}
    for fid, o, d, _, _ in FLUXOS:
        saidas[o].append(fid)
        entradas[d].append(fid)

    for nid, (tipo, nome, _, _, _) in NOS.items():
        io = "".join(f"<bpmn:incoming>{f}</bpmn:incoming>" for f in entradas[nid])
        io += "".join(f"<bpmn:outgoing>{f}</bpmn:outgoing>" for f in saidas[nid])
        proc.append(f'<bpmn:{tipo} id="{nid}" name="{esc(nome)}">{io}</bpmn:{tipo}>')
        x, y, w, h = caixa(nid)
        extra = ' isMarkerVisible="true"' if tipo == "exclusiveGateway" else ""
        di.append(
            f'<bpmndi:BPMNShape id="{nid}_di" bpmnElement="{nid}"{extra}>'
            f'<dc:Bounds x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}"/></bpmndi:BPMNShape>'
        )

    for fid, o, d, rotulo, meio in FLUXOS:
        nome = f' name="{esc(rotulo)}"' if rotulo else ""
        proc.append(f'<bpmn:sequenceFlow id="{fid}"{nome} sourceRef="{o}" targetRef="{d}"/>')
        oc, dc_ = NOS[o][3:5], NOS[d][3:5]
        p_ini = borda(o, meio[0] if meio else dc_)
        p_fim = borda(d, meio[-1] if meio else oc)
        pontos = [p_ini, *meio, p_fim]
        wps = "".join(f'<di:waypoint x="{px:.0f}" y="{py:.0f}"/>' for px, py in pontos)
        di.append(f'<bpmndi:BPMNEdge id="{fid}_di" bpmnElement="{fid}">{wps}</bpmndi:BPMNEdge>')

    altura = sum(h for _, h in LANES.values())
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
  id="Defs_AvaliaMed" targetNamespace="http://avaliamed.local/bpmn" exporter="gerar_bpmn.py" exporterVersion="1.0">
  <bpmn:collaboration id="Colab_1">
    <bpmn:participant id="Pool_AvaliaMed" name="Avaliar médico (AvaliaMed)" processRef="Proc_Avaliar"/>
  </bpmn:collaboration>
  <bpmn:process id="Proc_Avaliar" name="Avaliar médico" isExecutable="false">
    {chr(10).join("    " + p for p in proc)}
  </bpmn:process>
  <bpmndi:BPMNDiagram id="Diagrama_1">
    <bpmndi:BPMNPlane id="Plano_1" bpmnElement="Colab_1">
      <bpmndi:BPMNShape id="Pool_di" bpmnElement="Pool_AvaliaMed" isHorizontal="true">
        <dc:Bounds x="{POOL_X}" y="0" width="{POOL_W}" height="{altura}"/></bpmndi:BPMNShape>
      {chr(10).join("      " + d for d in di)}
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
"""


if __name__ == "__main__":
    destino = Path(__file__).with_name("processo-avaliacao.bpmn")
    destino.write_text(gerar(), encoding="utf-8", newline="\n")
    print(f"Gerado: {destino}")
