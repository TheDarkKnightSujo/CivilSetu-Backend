from flask import Flask
from extensions import db
from config import Config
from routes.auth_routes import auth_bp
from routes.ml_routes import ml_bp  # if you have ML routes
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(ml_bp, url_prefix="/ml")

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # will create tables in Supabase
    app.run(debug=True, host="0.0.0.0", port=5000)
