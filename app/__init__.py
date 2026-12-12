from flask import Flask, render_template


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return render_template("index.html")

    from app.routes.analysis import analysis_bp

    app.register_blueprint(analysis_bp)

    return app