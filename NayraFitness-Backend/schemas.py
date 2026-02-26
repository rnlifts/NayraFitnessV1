# Imports - bring in pydantic for data validation | section1
from typing import List, Optional

from pydantic import BaseModel, EmailStr


# User Schemas - validates user registration and login data | section2
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True

# Basic Info Schemas - validates basic info and training background | section3
class BasicInfoCreate(BaseModel):
    age: Optional[int] = None
    gender: Optional[str] = None
    height_cm: Optional[float] = None
    weight_kg: Optional[float] = None
    sleep_hours: Optional[float] = None
    goes_to_gym: Optional[bool] = None
    workout_days_per_week: Optional[int] = None
    experience_level: Optional[str] = None
    sports: Optional[str] = None
    strongest_body_part: Optional[str] = None
    weakest_body_part: Optional[str] = None

class BasicInfoResponse(BasicInfoCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# Health History Schemas - validates health and injury data | section4
class HealthHistoryCreate(BaseModel):
    medical_conditions: Optional[str] = None
    injuries: Optional[str] = None
    pain_areas: Optional[str] = None
    training_styles: Optional[str] = None
    constraints: Optional[str] = None

class HealthHistoryResponse(HealthHistoryCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# Diet Schemas - validates diet and food preference data | section5
class DietCreate(BaseModel):
    diet_pattern: Optional[str] = None
    allergies: Optional[str] = None
    foods_to_avoid: Optional[str] = None
    meal_frequency: Optional[int] = None
    additional_info: Optional[str] = None

class DietResponse(DietCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# Workout Plan Schemas - validates workout plan data | section6
class WorkoutPlanExerciseCreate(BaseModel):
    exercise_id: str
    sets: int
    reps: int
    rest_seconds: Optional[int] = None
    notes: Optional[str] = None
    order: Optional[int] = None

class WorkoutPlanCreate(BaseModel):
    name: str
    description: Optional[str] = None
    day_of_week: Optional[str] = None
    exercises: list[WorkoutPlanExerciseCreate] = []

class WorkoutPlanExerciseResponse(WorkoutPlanExerciseCreate):
    id: int
    plan_id: int

    class Config:
        from_attributes = True

class WorkoutPlanResponse(BaseModel):
    id: int
    user_id: int
    name: str
    description: Optional[str] = None
    day_of_week: Optional[str] = None
    is_active: bool
    exercises: list[WorkoutPlanExerciseResponse] = []

    class Config:
        from_attributes = True

# Workout Log Schemas - validates workout logging data | section7
class WorkoutSetLogCreate(BaseModel):
    exercise_id: str
    set_number: int
    weight_kg: Optional[float] = None
    reps_completed: int
    rpe: Optional[float] = None
    rest_seconds: Optional[int] = None

class WorkoutLogCreate(BaseModel):
    plan_id: Optional[int] = None
    date: str
    duration_minutes: Optional[int] = None
    notes: Optional[str] = None
    sets: list[WorkoutSetLogCreate] = []

class WorkoutSetLogResponse(WorkoutSetLogCreate):
    id: int
    log_id: int

    class Config:
        from_attributes = True

class WorkoutLogResponse(BaseModel):
    id: int
    user_id: int
    plan_id: Optional[int] = None
    date: str
    duration_minutes: Optional[int] = None
    notes: Optional[str] = None
    sets: list[WorkoutSetLogResponse] = []

    class Config:
        from_attributes = True