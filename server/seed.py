
from datetime import date, timedelta

from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():

    # Clear existing records
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create exercises
    pushups = Exercise(
        name="Push-ups",
        category="Strength",
        equipment_needed=False
    )

    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    plank = Exercise(
        name="Plank",
        category="Strength",
        equipment_needed=False
    )

    db.session.add_all([pushups, squats, running, plank])
    db.session.flush()

    # Create workouts
    workout1 = Workout(
        date=date.today(),
        duration_minutes=60,
        notes="Monday strength training"
    )

    workout2 = Workout(
        date=date.today() + timedelta(days=1),
        duration_minutes=45,
        notes="Tuesday cardio training"
    )

    db.session.add_all([workout1, workout2])
    db.session.flush()

    # Associate exercises with workouts
    entries = [
        WorkoutExercise(
            workout=workout1,
            exercise=pushups,
            sets=3,
            reps=15
        ),
        WorkoutExercise(
            workout=workout1,
            exercise=squats,
            sets=4,
            reps=12
        ),
        WorkoutExercise(
            workout=workout1,
            exercise=plank,
            sets=3,
            duration_seconds=60
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=running,
            duration_seconds=1800
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=pushups,
            sets=2,
            reps=20
        )
    ]

    db.session.add_all(entries)
    db.session.commit()

    print("Database seeded successfully!")
