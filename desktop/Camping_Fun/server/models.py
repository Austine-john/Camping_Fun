from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Camper(db.Model):
    __tablename__ = "campers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    age = db.Column(db.Integer, nullable=False)

    signups = db.relationship(
        "Signup",
        back_populates="camper",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def to_dict(self):
        return {"id": self.id, "name": self.name, "age": self.age}

    def to_dict_with_signups(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "signups": [s.to_dict_with_activity() for s in self.signups],
        }

    def is_valid(self):
        # name required, age 8..18 inclusive
        if not self.name or not isinstance(self.name, str):
            return False
        if not isinstance(self.age, int):
            return False
        if not (8 <= self.age <= 18):
            return False
        return True

class Activity(db.Model):
    __tablename__ = "activities"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    difficulty = db.Column(db.Integer, nullable=False)

    signups = db.relationship(
        "Signup",
        back_populates="activity",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def to_dict(self):
        return {"id": self.id, "name": self.name, "difficulty": self.difficulty}

class Signup(db.Model):
    __tablename__ = "signups"

    id = db.Column(db.Integer, primary_key=True)
    camper_id = db.Column(db.Integer, db.ForeignKey("campers.id", ondelete="CASCADE"), nullable=False)
    activity_id = db.Column(db.Integer, db.ForeignKey("activities.id", ondelete="CASCADE"), nullable=False)
    time = db.Column(db.Integer, nullable=False)  # 0..23

    camper = db.relationship("Camper", back_populates="signups")
    activity = db.relationship("Activity", back_populates="signups")

    def to_dict(self):
        return {"id": self.id, "camper_id": self.camper_id, "activity_id": self.activity_id, "time": self.time}

    def to_dict_with_nested(self):
        d = self.to_dict()
        d["activity"] = self.activity.to_dict() if self.activity else None
        d["camper"] = self.camper.to_dict() if self.camper else None
        return d

    def to_dict_with_activity(self):
        # used when nested under camper signups (activity included)
        d = {
            "id": self.id,
            "camper_id": self.camper_id,
            "activity_id": self.activity_id,
            "time": self.time,
            "activity": self.activity.to_dict() if self.activity else None,
        }
        return d

    def is_valid(self):
        if not isinstance(self.time, int):
            return False
        if not (0 <= self.time <= 23):
            return False
        # camper_id and activity_id must be present; higher-level code will ensure they exist
        return True
