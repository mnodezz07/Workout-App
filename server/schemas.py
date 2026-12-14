
from marshmallow import Schema, fields, validate


# ==========================================
# WORKOUT SUMMARY SCHEMA
# ==========================================

class WorkoutSummarySchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date()
    duration_minutes = fields.Int()
    notes = fields.Str(allow_none=True)


# ==========================================
# EXERCISE SCHEMA
# ==========================================

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    category = fields.Str(
        required=True,
        validate=validate.OneOf([
            "Kenyan Athletics",
            "Rope Training",
            "Team Sports",
            "Traditional Dance",
            "Traditional Fitness",
            "Outdoor Fitness",
            "Functional Fitness"
        ])
    )

    equipment_needed = fields.Bool(required=True)

    workouts = fields.Nested(
        WorkoutSummarySchema,
        many=True,
        dump_only=True
    )


# ==========================================
# WORKOUT EXERCISE SCHEMA
# ==========================================

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)

    reps = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    sets = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    duration_seconds = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    exercise = fields.Nested(
        ExerciseSchema,
        dump_only=True
    )


# ==========================================
# WORKOUT SCHEMA
# ==========================================

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    notes = fields.Str(allow_none=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )
