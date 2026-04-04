from app import app, db, Activity

event = {
    "name": "BITS HYD E-Summit",
    "date": "02 - 05 April 2026",
    "venue": "BITS Hyderabad",
    "overview": "about that esummit",
    "event_type": "upcoming"
}

with app.app_context():
    # Insert safely without duplicating
    if not Activity.query.filter_by(name=event["name"]).first():
        new_activity = Activity(
            name=event["name"],
            date=event["date"],
            venue=event["venue"],
            overview=event["overview"],
            event_type=event["event_type"]
        )
        db.session.add(new_activity)
        db.session.commit()
        print("Event added successfully to the database.")
    else:
        print("Event already exists.")
