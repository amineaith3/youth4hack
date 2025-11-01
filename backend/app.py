# backend/app.py
import os
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config.from_object("config.Config")

    # Register blueprints
    from modules.yield_predictor import yield_bp
    from modules.water_productivity import water_bp
    from modules.about import about_bp

    app.register_blueprint(yield_bp, url_prefix="/yield-predictor")
    app.register_blueprint(water_bp, url_prefix="/water-productivity")
    app.register_blueprint(about_bp, url_prefix="/about")

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app

if __name__ == "__main__":
    app = create_app()
    debug = os.getenv("FLASK_ENV", "production") == "development"
    port = int(os.getenv("PORT", 3000))
    app.run(host="0.0.0.0", port=port, debug=debug)
