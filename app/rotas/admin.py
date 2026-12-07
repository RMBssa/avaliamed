from functools import wraps

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .. import repositorios as repo
from .. import servicos

bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_obrigatorio(view):
    @wraps(view)
    @login_required
    def envoltorio(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)
        return view(*args, **kwargs)

    return envoltorio


@bp.route("/medicos", methods=["GET", "POST"])
@admin_obrigatorio
def medicos():
    if request.method == "POST":
        try:
            medico = servicos.cadastrar_medico(
                request.form.get("nome"),
                request.form.get("crm"),
                request.form.get("uf"),
                request.form.get("especialidade"),
                request.form.get("cidade"),
            )
            flash(f"{medico.nome} cadastrado(a).", "ok")
            return redirect(url_for("admin.medicos"))
        except servicos.RegraNegocioError as erro:
            flash(str(erro), "erro")
    return render_template(
        "admin/medicos.html", resultados=servicos.buscar_medicos(), ufs=sorted(servicos.UFS_VALIDAS)
    )


@bp.route("/moderacao")
@admin_obrigatorio
def moderacao():
    return render_template("admin/moderacao.html", pendentes=repo.listar_avaliacoes_pendentes())


@bp.route("/moderacao/<int:avaliacao_id>", methods=["POST"])
@admin_obrigatorio
def moderar(avaliacao_id):
    aprovar = request.form.get("decisao") == "aprovar"
    try:
        servicos.moderar(current_user, avaliacao_id, aprovar)
        flash("Avaliação aprovada." if aprovar else "Avaliação rejeitada.", "ok")
    except servicos.RegraNegocioError as erro:
        flash(str(erro), "erro")
    return redirect(url_for("admin.moderacao"))
