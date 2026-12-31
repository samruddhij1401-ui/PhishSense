
from flask import Flask, render_template

from app.services.database import init_db, DATABASE_PATH
from app.routes.analysis import analysis_bp
from app.routes.quiz import quiz_bp
from app.routes.progress import progress_bp


def create_app(test_config=None):
    app = Flask(__name__)

    # Default database configuration
    app.config["DATABASE"] = DATABASE_PATH

    # Apply custom configuration when provided
    if test_config is not None:
        app.config.update(test_config)

    # Initialize the selected database
    with app.app_context():
        init_db()

    @app.route("/")
    def home():
        return render_template("index.html")

    # Register application routes
    app.register_blueprint(analysis_bp)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(progress_bp)

    return app
