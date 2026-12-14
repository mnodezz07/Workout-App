from app import app
from models import db, Exercise

exercises = [
    {
        "name": "Hill Sprints",
        "category": "Kenyan Athletics",
        "equipment_needed": False
    },
    {
        "name": "Skipping Rope",
        "category": "Rope Training",
        "equipment_needed": True
    },
    {
        "name": "Football Drills",
        "category": "Team Sports",
        "equipment_needed": True
    },
    {
        "name": "Ngoma Dance",
        "category": "Traditional Dance",
        "equipment_needed": False
    },
    {
        "name": "Long-Distance Running",
        "category": "Kenyan Athletics",
        "equipment_needed": False
    },
    {
        "name": "Maasai Jumping",
        "category": "Traditional Fitness",
        "equipment_needed": False
    },
    {
        "name": "Mountain Hiking",
        "category": "Outdoor Fitness",
        "equipment_needed": False
    },
    {
        "name": "Circuit Training",
        "category": "Functional Fitness",
        "equipment_needed": True
    }
]

with app.app_context():
    added = 0

    for item in exercises:
        existing = Exercise.query.filter_by(name=item["name"]).first()

        if existing:
            existing.category = item["category"]
            existing.equipment_needed = item["equipment_needed"]
            print(f"Updated: {item['name']}")
        else:
            exercise = Exercise(**item)
            db.session.add(exercise)
            added += 1
            print(f"Added: {item['name']}")

    db.session.commit()

    print(f"\nDatabase update complete. New exercises added: {added}")
