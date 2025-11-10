from flask import Flask
import os
from flask import Flask, jsonify
from flask_migrate import Migrate
from models import db, Camper, Activity, Signup
from routes import register_routes
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)
    database_url = os.environ.get("DATABASE_URL", "sqlite:///camp.db")
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    Migrate(app, db)

    register_routes(app)

    @app.route("/")
    def index():
        return jsonify({"message": "Access Camp API"}), 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)


