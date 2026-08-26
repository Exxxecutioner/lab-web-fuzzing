import io
import os
import zipfile

from flask import Flask, Response, render_template, request, send_file

app = Flask(__name__)

FLAG_DIRECTORY = os.environ.get("FLAG_DIRECTORY", "flag{missing_env_var}")
FLAG_HIDDEN_FILES = os.environ.get("FLAG_HIDDEN_FILES", "flag{missing_env_var}")
FLAG_PARAMETER = os.environ.get("FLAG_PARAMETER", "flag{missing_env_var}")
FLAG_VHOST = os.environ.get("FLAG_VHOST", "flag{missing_env_var}")
FLAG_WILDCARD = os.environ.get("FLAG_WILDCARD", "flag{missing_env_var}")

MOCK_USERS = {
    "1": {"id": "1", "name": "Alice Silva", "email": "alice@acme.corp"},
    "2": {"id": "2", "name": "Bruno Costa", "email": "bruno@acme.corp"},
}

INTERNAL_HOST = "internal.lab.local"

UNDER_CONSTRUCTION = """<!DOCTYPE html>
<html><head><title>Em construção</title></head>
<body><h1>Em construção</h1><p>Esta página ainda não está pronta.</p></body></html>
"""

WILDCARD_BODY = """<!DOCTYPE html>
<html><head><title>Acme Corp</title></head>
<body><h1>Acme Corp</h1><p>Página carregada com sucesso.</p></body></html>
"""


def build_backup_zip() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(
            "backup_notes.txt",
            "Backup antigo do servidor de staging.\n"
            "Lembrete: remover este arquivo do deploy de produção.\n\n"
            f"{FLAG_HIDDEN_FILES}\n",
        )
    buffer.seek(0)
    return buffer.read()


BACKUP_ZIP_BYTES = build_backup_zip()


@app.route("/")
def index():
    if request.host.split(":")[0] == INTERNAL_HOST:
        return render_template("internal.html", flag=FLAG_VHOST)
    return render_template("index.html")


# --- Cenário 1: Directory Fuzzing ---

@app.route("/admin")
def admin():
    return render_template("admin.html", flag=FLAG_DIRECTORY)


@app.route("/backup")
@app.route("/dev")
@app.route("/test")
@app.route("/old")
def noise_directories():
    return Response(UNDER_CONSTRUCTION, mimetype="text/html")


# --- Cenário 2: Hidden Files ---

@app.route("/.env")
def dot_env():
    body = (
        "APP_ENV=production\n"
        "DB_HOST=127.0.0.1\n"
        "DB_USER=acme_admin\n"
        "DB_PASS=Sup3rS3cret!\n"
        "SECRET_KEY=not-the-real-key\n"
        f"# {FLAG_HIDDEN_FILES}\n"
    )
    return Response(body, mimetype="text/plain")


@app.route("/.git/config")
def dot_git_config():
    body = (
        "[core]\n"
        "\trepositoryformatversion = 0\n"
        "\tfilemode = true\n"
        "[remote \"origin\"]\n"
        "\turl = https://git.acme.corp/internal/portal.git\n"
        "\tfetch = +refs/heads/*:refs/remotes/origin/*\n"
    )
    return Response(body, mimetype="text/plain")


@app.route("/backup.zip")
def backup_zip():
    return send_file(
        io.BytesIO(BACKUP_ZIP_BYTES),
        mimetype="application/zip",
        as_attachment=True,
        download_name="backup.zip",
    )


@app.route("/config.php.bak")
def config_php_bak():
    body = (
        "<?php\n"
        "// backup config file, remove before deploy\n"
        "$db_host = 'localhost';\n"
        "$db_user = 'root';\n"
        "$db_pass = '';\n"
        "?>\n"
    )
    return Response(body, mimetype="text/plain")


@app.route("/index.php~")
def index_php_tilde():
    body = (
        "<?php\n"
        "// old version, editor swap file leftover\n"
        "echo 'Welcome to Acme Corp';\n"
        "?>\n"
    )
    return Response(body, mimetype="text/plain")


# --- Cenário 3: Parameter Fuzzing ---

@app.route("/profile")
def profile():
    user_id = request.args.get("id", "1")
    user = MOCK_USERS.get(user_id, MOCK_USERS["1"])

    debug = request.args.get("debug", "").lower() == "true"
    admin_param = request.args.get("admin") == "1"
    role_admin = request.args.get("role", "").lower() == "admin"

    extra = None
    if debug or admin_param or role_admin:
        extra = {
            "role": "admin",
            "permissions": "read, write, delete, manage_users",
            "flag": FLAG_PARAMETER,
        }

    return render_template("profile.html", user=user, extra=extra)


# --- Cenário 5: Falso Positivo / Wildcard ---
# Rota real que só se destaca do ruído do catch-all pelo tamanho da resposta.

@app.route("/hidden-real-path")
def hidden_real_path():
    body = (
        "<!DOCTYPE html>\n"
        "<html><head><title>Área restrita</title></head>\n"
        "<body>\n"
        "<h1>Você encontrou a rota real</h1>\n"
        f"<p>Flag: {FLAG_WILDCARD}</p>\n"
        "</body></html>\n"
    )
    return Response(body, mimetype="text/html")


@app.route("/<path:subpath>")
def catch_all(subpath):
    return Response(WILDCARD_BODY, status=200, mimetype="text/html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
