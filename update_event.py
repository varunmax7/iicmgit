from app import app, db, Activity

with app.app_context():
    event = Activity.query.filter_by(name="BITS HYD E-Summit").first()
    if event:
        event.overview = "Features exciting events including Launchpad and the DP World Hackathon."
        db.session.commit()
        print("Updated event overview successfully.")
    else:
        print("Event not found.")
