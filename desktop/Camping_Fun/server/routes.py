from flask import request, jsonify
from models import db, Camper, Activity, Signup

def register_routes(app):
    @app.route("/campers", methods=["GET"])
    def list_campers():
        campers = Camper.query.all()
        return jsonify([c.to_dict() for c in campers]), 200

    @app.route("/campers/<int:id>", methods=["GET"])
    def camper_detail(id):
        camper = Camper.query.get(id)
        if not camper:
            return jsonify({"error": "Camper not found"}), 404
        return jsonify(camper.to_dict_with_signups()), 200

    @app.route("/campers", methods=["POST"])
    def create_camper():
        data = request.get_json() or {}
        name = data.get("name")
        age = data.get("age")
        # coerce age to int if possible
        try:
            age_val = int(age)
        except Exception:
            return jsonify({"errors": ["validation errors"]}), 400

        camper = Camper(name=name, age=age_val)
        if not camper.is_valid():
            return jsonify({"errors": ["validation errors"]}), 400

        db.session.add(camper)
        db.session.commit()
        return jsonify(camper.to_dict()), 201

    @app.route("/campers/<int:id>", methods=["PATCH"])
    def update_camper(id):
        camper = Camper.query.get(id)
        if not camper:
            return jsonify({"error": "Camper not found"}), 404

        data = request.get_json() or {}
        if "name" in data:
            camper.name = data.get("name")
        if "age" in data:
            try:
                camper.age = int(data.get("age"))
            except Exception:
                return jsonify({"errors": ["validation errors"]}), 400

        if not camper.is_valid():
            return jsonify({"errors": ["validation errors"]}), 400

        db.session.commit()
        return jsonify(camper.to_dict()), 202

    @app.route("/activities", methods=["GET"])
    def list_activities():
        activities = Activity.query.all()
        return jsonify([a.to_dict() for a in activities]), 200

    @app.route("/activities/<int:id>", methods=["DELETE"])
    def delete_activity(id):
        activity = Activity.query.get(id)
        if not activity:
            return jsonify({"error": "Activity not found"}), 404
        # cascade will delete its signups via relationship on delete
        db.session.delete(activity)
        db.session.commit()
        return ("", 204)

    @app.route("/signups", methods=["POST"])
    def create_signup():
        data = request.get_json() or {}
        camper_id = data.get("camper_id")
        activity_id = data.get("activity_id")
        time = data.get("time")
        # must be integers
        try:
            camper_id = int(camper_id)
            activity_id = int(activity_id)
            time = int(time)
        except Exception:
            return jsonify({"errors": ["validation errors"]}), 400

        camper = Camper.query.get(camper_id)
        activity = Activity.query.get(activity_id)
        if not camper or not activity:
            return jsonify({"errors": ["validation errors"]}), 400

        signup = Signup(camper_id=camper_id, activity_id=activity_id, time=time)
        if not signup.is_valid():
            return jsonify({"errors": ["validation errors"]}), 400

        db.session.add(signup)
        db.session.commit()
        return jsonify(signup.to_dict_with_nested()), 201
