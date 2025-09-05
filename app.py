from flask import Flask
from routes.user_routes import user_bp
# from routes.issue_routes import issue_bp

def create_app():
    app = Flask(__name__)
    # app.config.from_object("config.Config")

    # Register Blueprints
    app.register_blueprint(user_bp, url_prefix="/users")
    # app.register_blueprint(issue_bp, url_prefix="/issues")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
