from app import app, Activity, db

with app.app_context():
    upcoming_count = Activity.query.filter_by(event_type='upcoming').count()
    past_count = Activity.query.filter_by(event_type='past').count()
    print(f"Upcoming count: {upcoming_count}")
    print(f"Past count: {past_count}")
    
    all_activities = Activity.query.all()
    print("\nAll activities in DB:")
    for a in all_activities:
        print(f"ID: {a.id}, Name: {a.name[:30]}..., Type: {a.event_type}")
