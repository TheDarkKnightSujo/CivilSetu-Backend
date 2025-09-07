# backend/app.py
from flask import Flask
from config import Config
from extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize db
    db.init_app(app)

    # Import blueprints inside the function to avoid circular imports
    from routes.user_routes import user_bp
    from routes.feedback_routes import feedback_bp
    from routes.report_routes import report_bp
    from routes.department_routes import dept_bp
    from routes.worker_routes import worker_bp
    from routes.auth_routes import auth_bp



    # Register blueprints with proper prefixes
    app.register_blueprint(user_bp, url_prefix="/users")
    app.register_blueprint(feedback_bp, url_prefix="/feedback")
    app.register_blueprint(report_bp)
    app.register_blueprint(dept_bp)
    app.register_blueprint(worker_bp, url_prefix="")
    app.register_blueprint(auth_bp)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
