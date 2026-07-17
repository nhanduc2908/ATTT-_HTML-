import os
from flask import Flask, jsonify, render_template

from config import settings


def create_app() -> Flask:
    # Static/template folders are resolved relative to this file by Flask defaults,
    # but we keep explicit paths for enterprise clarity.
    base_dir = os.path.dirname(os.path.abspath(__file__))
    template_folder = os.path.join(base_dir, "templates")
    static_folder = os.path.join(base_dir, "static")

    app = Flask(
        __name__,
        template_folder=template_folder,
        static_folder=static_folder,
    )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "app": settings.app_name})

    @app.get("/")
    def index():
        # If templates are not created yet, this will fail at runtime. It's fine for skeleton.
        return render_template("dashboard.html")

    # API blueprints / route modules can be imported here later:
    # from web.api.document_api import document_bp
    # app.register_blueprint(document_bp)

    return app
