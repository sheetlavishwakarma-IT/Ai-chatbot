"""
app.py
======
Application entry point. Creates and configures the Flask app,
registers all blueprints, and creates database tables on first run.

Run with:  python app.py
Then open: http://127.0.0.1:5000
"""
import os
from flask import Flask, render_template, jsonify
from config import Config
from extensions import db

# Importing models registers them with SQLAlchemy metadata
import models  # noqa: F401


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Ensure the database/ folder exists before SQLite tries to create the file
    db_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "database")
    os.makedirs(db_dir, exist_ok=True)

    db.init_app(app)

    # ---- Register blueprints -------------------------------------------------
    from routes.chat import chat_bp
    from routes.admin import admin_bp
    from routes.faq import faq_bp
    from routes.dashboard import dashboard_bp

    app.register_blueprint(chat_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(faq_bp)
    app.register_blueprint(dashboard_bp)

    # ---- Public student-facing homepage --------------------------------------
    @app.route("/")
    def index():
        return render_template("index.html")

    # ---- Download GITM Research Report PDF -----------------------------------
    @app.route("/download/research-report")
    def download_report():
        from flask import send_file
        pdf_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "GITM_Lucknow_Complete_Research_Report.pdf")
        if os.path.exists(pdf_path):
            return send_file(pdf_path, as_attachment=True, download_name="GITM_Lucknow_Complete_Research_Report.pdf")
        return jsonify({"success": False, "error": "Report file not found."}), 404

    # ---- Download Complete Project ZIP ---------------------------------------
    @app.route("/download/project-zip")
    def download_zip():
        from flask import send_file
        zip_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "GITM_College_Chatbot_Project_Complete.zip")
        if not os.path.exists(zip_path):
            zip_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "GITM_College_Chatbot_Project.zip")
        if os.path.exists(zip_path):
            return send_file(zip_path, as_attachment=True, download_name="GITM_College_Chatbot_Project_Complete.zip")
        return jsonify({"success": False, "error": "Zip file not found."}), 404

    # ---- Download Project Presentation PPTX ---------------------------------
    @app.route("/download/presentation")
    def download_presentation():
        from flask import send_file
        pptx_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "GITM_College_Chatbot_Presentation.pptx")
        if os.path.exists(pptx_path):
            return send_file(pptx_path, as_attachment=True, download_name="GITM_College_Chatbot_Presentation.pptx")
        return jsonify({"success": False, "error": "Presentation file not found."}), 404

    # ---- Friendly error handlers ----------------------------------------------
    @app.errorhandler(404)
    def not_found(e):
        if "/api/" in (str(e.description) or "") or _wants_json():
            return jsonify({"success": False, "error": "Resource not found."}), 404
        return render_template("index.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"success": False, "error": "An internal server error occurred."}), 500

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"success": False, "error": "Bad request."}), 400

    with app.app_context():
        db.create_all()

    return app


def _wants_json():
    # pyrefly: ignore[missing-import]
    from flask import request 
    return request.path.startswith("/api/")


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    try:
        app.run(debug=True, host="127.0.0.1", port=port)
    except OSError as e:
        if getattr(e, "errno", None) == 48 and port == 5000:
            print("Port 5000 is already in use (common on macOS due to AirPlay Receiver). Falling back to port 5001...")
            app.run(debug=True, host="127.0.0.1", port=5001)
        else:
            raise
