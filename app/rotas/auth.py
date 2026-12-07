from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user

from .. import servicos

bp = Blueprint("auth", __name__)


@bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        try:
            usuario = servicos.cadastrar_paciente(
                request.form.get("nome"), request.form.get("email"), request.form.get("senha")
            )
        except servicos.RegraNegocioError as erro:
            flash(str(erro), "erro")
            return render_template("cadastro.html"), 400
        login_user(usuario)
        flash("Conta criada com sucesso!", "ok")
        return redirect(url_for("medicos.index"))
    return render_template("cadastro.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = servicos.autenticar(request.form.get("email"), request.form.get("senha"))
        if usuario is None:
            flash("E-mail ou senha incorretos.", "erro")
            return render_template("login.html"), 401
        login_user(usuario)
        destino = request.args.get("next")
        # Evita redirecionamento aberto: só aceita caminhos internos.
        if not destino or not destino.startswith("/") or destino.startswith("//"):
            destino = url_for("medicos.index")
        return redirect(destino)
    return render_template("login.html")


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu da sua conta.", "ok")
    return redirect(url_for("medicos.index"))
