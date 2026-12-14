# Workout  APP
## Overview

The Workout Tracking API is a RESTful backend application developed using Python, Flask, SQLAlchemy and Marshmallow.

The API allows trainers to create, view and delete workouts and exercises, as well as associate multiple exercises with individual workouts while tracking sets, repetitions and duration.

## Features

- Create, retrieve and delete workouts.
- Create, retrieve and delete exercises.
- Associate multiple exercises with a workout.
- Reuse exercises across different workouts.
- Track sets, repetitions and exercise duration.
- Validate incoming API requests using Marshmallow.
- Enforce database constraints and model-level validations.
- Serialize database records into JSON responses.
- Manage database migrations using Flask-Migrate.

## Technologies Used

- Python 3.8.13+
- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 3.1.0
- SQLAlchemy
- Marshmallow 3.20.1
- SQLite
- Pipenv
- Git and GitHub

## Database Models

### 1. Exercise

Stores reusable exercises.

| Field | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Exercise name |
| category | String | Exercise category |
| equipment_needed | Boolean | Whether equipment is required |

### 2. Workout

Stores individual workout sessions.

| Field | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| date | Date | Workout date |
| duration_minutes | Integer | Workout duration |
| notes | Text | Additional workout information |

### 3. WorkoutExercise

Association model connecting workouts and exercises.

| Field | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| workout_id | Integer | Foreign key to Workout |
| exercise_id | Integer | Foreign key to Exercise |
| reps | Integer | Number of repetitions |
| sets | Integer | Number of sets |
| duration_seconds | Integer | Exercise duration |

## Database Relationships

- A Workout has many WorkoutExercises.
- An Exercise has many WorkoutExercises.
- A WorkoutExercise belongs to a Workout.
- A WorkoutExercise belongs to an Exercise.
- A Workout has many Exercises through WorkoutExercise.
- An Exercise has many Workouts through WorkoutExercise.


## Installation and Setup
### 1. Clone the repository
```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd workout-app
```
### 2. Create the virtual environment
```bash
pipenv --python 3
```
### 3. Install dependencies
```bash
pipenv install
```
### 4. Activate the environment
```bash
pipenv shell
```
### 5. Navigate to the server directory
```bash
cd server
```
### 6. Configure Flask
```bash
export FLASK_APP=app.py
```
### 7. Initialize database migrations
```bash
flask db init
flask db migrate -m "Initial database migration"
flask db upgrade
```
Run `flask db init` only when the migrations directory does not already exist.

### 8. Seed the database
From the project root:
```bash
python server/seed.py
```
### 9. Start the application
From the server directory:
```bash
python3 app.py
```
The application runs at:
```text
http://127.0.0.1:5555
``
## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<id>` | Retrieve a specific workout |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<id>` | Retrieve a specific exercise |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |


This project was developed for educational purposes as part of the Moringa School Flask SQLAlchemy summative lab.
