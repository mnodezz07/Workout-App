
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from marshmallow import ValidationError

from models import db, Exercise, Workout, WorkoutExercise
from schemas import (
    ExerciseSchema,
    WorkoutSchema,
    WorkoutExerciseSchema
)

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)


# Initialize schemas
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()


@app.route("/")
def home():
    return jsonify({
        "message": "Workout Tracking API is running",
        "status": "success"
    }), 200


# --------------------------------------------------
# WORKOUT ENDPOINTS
# --------------------------------------------------

# GET all workouts
@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    return jsonify(workouts_schema.dump(workouts)), 200


# GET one workout
@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify(workout_schema.dump(workout)), 200


# POST create workout
@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be JSON"}), 400

    try:
        validated_data = workout_schema.load(data)

        workout = Workout(**validated_data)

        db.session.add(workout)
        db.session.commit()

        return jsonify(workout_schema.dump(workout)), 201

    except ValidationError as err:
        db.session.rollback()
        return jsonify({"errors": err.messages}), 400

    except (ValueError, TypeError) as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database constraint violation"}), 400

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500


# DELETE workout
@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    try:
        db.session.delete(workout)
        db.session.commit()

        return jsonify({
            "message": "Workout deleted successfully"
        }), 200

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Could not delete workout"}), 500


# --------------------------------------------------
# EXERCISE ENDPOINTS
# --------------------------------------------------

# GET all exercises
@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()

    return jsonify(exercises_schema.dump(exercises)), 200


# GET one exercise
@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    return jsonify(exercise_schema.dump(exercise)), 200


# POST create exercise
@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be JSON"}), 400

    try:
        validated_data = exercise_schema.load(data)

        exercise = Exercise(**validated_data)

        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise_schema.dump(exercise)), 201

    except ValidationError as err:
        db.session.rollback()
        return jsonify({"errors": err.messages}), 400

    except (ValueError, TypeError) as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Exercise already exists or violates a database constraint"
        }), 400

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500


# DELETE exercise
@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    try:
        db.session.delete(exercise)
        db.session.commit()

        return jsonify({
            "message": "Exercise deleted successfully"
        }), 200

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Could not delete exercise"}), 500


# --------------------------------------------------
# WORKOUT EXERCISE ENDPOINT
# --------------------------------------------------

# POST add exercise to workout
@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be JSON"}), 400

    try:
        validated_data = workout_exercise_schema.load(data)

        if not any(
            validated_data.get(field) is not None
            for field in ("reps", "sets", "duration_seconds")
        ):
            return jsonify({
                "error": "Provide at least one of reps, sets or duration_seconds"
            }), 400

        existing = WorkoutExercise.query.filter_by(
            workout_id=workout_id,
            exercise_id=exercise_id
        ).first()

        if existing:
            return jsonify({
                "error": "Exercise already exists in this workout"
            }), 400

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            **validated_data
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify(
            workout_exercise_schema.dump(workout_exercise)
        ), 201

    except ValidationError as err:
        db.session.rollback()
        return jsonify({"errors": err.messages}), 400

    except (ValueError, TypeError) as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Duplicate workout exercise or database constraint violation"
        }), 400

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500


if __name__ == "__main__":
    app.run(port=5555, debug=True)
