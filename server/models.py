


from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint, UniqueConstraint

db = SQLAlchemy()



class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        viewonly=True
    )

    @validates("name")
    def validate_name(self, key, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Exercise name cannot be empty")

        return value.strip()

    @validates("category")


    
    def validate_category(self, key, value):

        allowed_categories = {
            "strength": "Strength",
            "cardio": "Cardio",
            "flexibility": "Flexibility",
            "balance": "Balance",
            "kenyan athletics": "Kenyan Athletics",
            "rope training": "Rope Training",
            "team sports": "Team Sports",
            "traditional dance": "Traditional Dance",
            "traditional fitness": "Traditional Fitness",
            "outdoor fitness": "Outdoor Fitness",
            "functional fitness": "Functional Fitness"
        }

        if not isinstance(value, str):
            raise ValueError("Category must be a string")

        normalized = value.strip().lower()

        if normalized not in allowed_categories:
            raise ValueError("Invalid exercise category")

        return allowed_categories[normalized]




class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    __table_args__ = (
        CheckConstraint(
            "duration_minutes > 0",
            name="check_workout_duration"
        ),
    )

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        viewonly=True
    )

    @validates("duration_minutes")
    def validate_duration(self, key, value):

        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Workout duration must be a positive integer")

        return value



class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    __table_args__ = (
        UniqueConstraint(
            "workout_id",
            "exercise_id",
            name="unique_workout_exercise"
        ),

        CheckConstraint(
            "reps IS NULL OR reps > 0",
            name="check_positive_reps"
        ),

        CheckConstraint(
            "sets IS NULL OR sets > 0",
            name="check_positive_sets"
        ),

        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds > 0",
            name="check_positive_duration_seconds"
        ),

        CheckConstraint(
            "reps IS NOT NULL OR sets IS NOT NULL OR duration_seconds IS NOT NULL",
            name="check_exercise_has_performance_data"
        )
    )

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("reps", "sets", "duration_seconds")
    def validate_performance(self, key, value):

        if value is not None:
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
                raise ValueError(
                    f"{key} must be a positive integer"
                )

        return value


