# Imports - bring in sqlalchemy tools to build tables | section1
from database import Base
from sqlalchemy import (ARRAY, Boolean, Column, Float, ForeignKey, Integer,
                        String)
from sqlalchemy.orm import relationship


# User Table - stores basic user account information | section2
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)

# Basic Info Table - stores basic info and training background | section3
class BasicInfo(Base):
    __tablename__ = "basic_info"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    height_cm = Column(Float, nullable=True)
    weight_kg = Column(Float, nullable=True)
    sleep_hours = Column(Float, nullable=True)
    goes_to_gym = Column(Boolean, nullable=True)
    workout_days_per_week = Column(Integer, nullable=True)
    experience_level = Column(String, nullable=True)
    sports = Column(String, nullable=True)
    strongest_body_part = Column(String, nullable=True)
    weakest_body_part = Column(String, nullable=True)

# Health Table - stores health and injury history | section4
class HealthHistory(Base):
    __tablename__ = "health_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    medical_conditions = Column(String, nullable=True)
    injuries = Column(String, nullable=True)
    pain_areas = Column(String, nullable=True)
    training_styles = Column(String, nullable=True)
    constraints = Column(String, nullable=True)

# Diet Table - stores diet and food preferences | section5
class Diet(Base):
    __tablename__ = "diet"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    diet_pattern = Column(String, nullable=True)
    allergies = Column(String, nullable=True)
    foods_to_avoid = Column(String, nullable=True)
    meal_frequency = Column(Integer, nullable=True)
    additional_info = Column(String, nullable=True)

    # Exercise Table - stores all exercises from ExerciseDB API | section6
# Exercise Table - stores all exercises from ExerciseDB API | section6
class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    exercise_id = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    body_part = Column(String, nullable=False)
    equipment = Column(String, nullable=False)
    target = Column(String, nullable=False)
    secondary_muscles = Column(String, nullable=True)
    instructions = Column(String, nullable=True)
    description = Column(String, nullable=True)
    difficulty = Column(String, nullable=True)
    category = Column(String, nullable=True)
    gif_url = Column(String, nullable=True)

# Workout Plan Table - stores user workout plans | section7
class WorkoutPlan(Base):
    __tablename__ = "workout_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    day_of_week = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

    exercises = relationship("WorkoutPlanExercise", backref="plan", lazy="joined")

# Workout Plan Exercise Table - stores exercises in a plan | section8
class WorkoutPlanExercise(Base):
    __tablename__ = "workout_plan_exercises"

    id = Column(Integer, primary_key=True, index=True)
    plan_id = Column(Integer, ForeignKey("workout_plans.id"), nullable=False)
    exercise_id = Column(String, nullable=False)
    sets = Column(Integer, nullable=False)
    reps = Column(Integer, nullable=False)
    rest_seconds = Column(Integer, nullable=True)
    notes = Column(String, nullable=True)
    order = Column(Integer, nullable=True)

# Workout Log Table - stores completed workout sessions | section9
class WorkoutLog(Base):
    __tablename__ = "workout_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    plan_id = Column(Integer, ForeignKey("workout_plans.id"), nullable=True)
    date = Column(String, nullable=False)
    duration_minutes = Column(Integer, nullable=True)
    notes = Column(String, nullable=True)

    sets = relationship("WorkoutSetLog", backref="log", lazy="joined")

# Workout Set Log Table - stores each set performed in a session | section10
class WorkoutSetLog(Base):
    __tablename__ = "workout_set_logs"

    id = Column(Integer, primary_key=True, index=True)
    log_id = Column(Integer, ForeignKey("workout_logs.id"), nullable=False)
    exercise_id = Column(String, nullable=False)
    set_number = Column(Integer, nullable=False)
    weight_kg = Column(Float, nullable=True)
    reps_completed = Column(Integer, nullable=False)
    rpe = Column(Float, nullable=True)
    rest_seconds = Column(Integer, nullable=True)