
from flask import Flask, render_template

from app.services.database import init_db
from app.routes.analysis import analysis_bp
from app.routes.quiz import quiz_bp
from app.routes.progress import progress_bp


def create_app():
    app = Flask(__name__)

    # Initialize the database
    init_db()

    @app.route("/")
    def home():
        return render_template("index.html")

    # Register application routes
    app.register_blueprint(analysis_bp)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(progress_bp)

    return app
