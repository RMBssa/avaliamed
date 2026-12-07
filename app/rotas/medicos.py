from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .. import repositorios as repo
from .. import servicos
from ..models import Avaliacao

bp = Blueprint("medicos", __name__)


@bp.route("/")
def index():
    termo = request.args.get("q", "")
    especialidade = request.args.get("especialidade", "")
    cidade = request.args.get("cidade", "")
    resultados = servicos.buscar_medicos(termo, especialidade, cidade)
    return render_template(
        "index.html",
        resultados=resultados,
        termo=termo,
        especialidade=especialidade,
        cidade=cidade,
        especialidades=repo.listar_especialidades(),
        cidades=repo.listar_cidades(),
    )


@bp.route("/medicos/<int:medico_id>")
def detalhe(medico_id):
    try:
        resumo = servicos.resumo_medico(medico_id)
    except servicos.RegraNegocioError:
        abort(404)
    minha = None
    if current_user.is_authenticated:
        minha = repo.buscar_avaliacao_do_paciente(current_user.id, medico_id)
    return render_template("medico.html", **resumo, minha=minha, PENDENTE=Avaliacao.PENDENTE)


@bp.route("/medicos/<int:medico_id>/avaliar", methods=["POST"])
@login_required
def avaliar(medico_id):
    try:
        avaliacao = servicos.avaliar_medico(
            current_user,
            medico_id,
            request.form.get("atendimento"),
            request.form.get("pontualidade"),
            request.form.get("explicacao"),
            request.form.get("comentario", ""),
        )
    except servicos.RegraNegocioError as erro:
        flash(str(erro), "erro")
        return redirect(url_for("medicos.detalhe", medico_id=medico_id))
    if avaliacao.status == Avaliacao.PENDENTE:
        flash("Avaliação recebida e enviada para moderação.", "aviso")
    else:
        flash("Obrigado! Sua avaliação foi publicada.", "ok")
    return redirect(url_for("medicos.detalhe", medico_id=medico_id))


@bp.route("/medicos/<int:medico_id>/avaliacao/excluir", methods=["POST"])
@login_required
def excluir_avaliacao(medico_id):
    try:
        servicos.excluir_minha_avaliacao(current_user, medico_id)
        flash("Sua avaliação foi removida.", "ok")
    except servicos.RegraNegocioError as erro:
        flash(str(erro), "erro")
    return redirect(url_for("medicos.detalhe", medico_id=medico_id))
