# simple seed script to create some data for testing
from app import create_app
from models import db, Camper, Activity, Signup

app = create_app()
app.app_context().push()

# wipe and recreate for seed convenience
db.drop_all()
db.create_all()

c1 = Camper(name="Caitlin", age=8)
c2 = Camper(name="Lizzie", age=9)
c3 = Camper(name="Nicholas Martinez", age=12)

a1 = Activity(name="Archery", difficulty=2)
a2 = Activity(name="Swimming", difficulty=3)
a3 = Activity(name="Listening to the birds chirp.", difficulty=1)
a4 = Activity(name="Hiking by the stream.", difficulty=2)

db.session.add_all([c1, c2, c3, a1, a2, a3, a4])
db.session.commit()

s1 = Signup(camper_id=c3.id, activity_id=a4.id, time=8)
s2 = Signup(camper_id=c3.id, activity_id=a3.id, time=1)
db.session.add_all([s1, s2])
db.session.commit()

print("Seeded database.")
