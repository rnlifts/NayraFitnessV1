# Imports - bring in all required libraries | section1
from database import get_db
from fastapi import APIRouter, Depends, Query
from models import Exercise
from sqlalchemy.orm import Session

router = APIRouter()

# Get All Exercises - returns all exercises with pagination | section2
@router.get("/exercises")
def get_exercises(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    exercises = db.query(Exercise).offset(skip).limit(limit).all()
    return exercises

# Search Exercises - search by name | section3
@router.get("/exercises/search")
def search_exercises(
    name: str = Query(...),
    db: Session = Depends(get_db)
):
    exercises = db.query(Exercise).filter(Exercise.name.ilike(f"%{name}%")).all()
    return exercises

# Filter by Body Part - returns exercises for specific body part | section4
@router.get("/exercises/bodypart/{body_part}")
def get_by_body_part(body_part: str, db: Session = Depends(get_db)):
    exercises = db.query(Exercise).filter(Exercise.body_part == body_part).all()
    return exercises

# Filter by Equipment - returns exercises for specific equipment | section5
@router.get("/exercises/equipment/{equipment}")
def get_by_equipment(equipment: str, db: Session = Depends(get_db)):
    exercises = db.query(Exercise).filter(Exercise.equipment == equipment).all()
    return exercises

# Filter by Difficulty - returns exercises by difficulty level | section6
@router.get("/exercises/difficulty/{difficulty}")
def get_by_difficulty(difficulty: str, db: Session = Depends(get_db)):
    exercises = db.query(Exercise).filter(Exercise.difficulty == difficulty).all()
    return exercises

# Get Single Exercise - returns one exercise by id | section7
@router.get("/exercises/{exercise_id}")
def get_exercise(exercise_id: str, db: Session = Depends(get_db)):
    exercise = db.query(Exercise).filter(Exercise.exercise_id == exercise_id).first()
    return exercise