# Imports - bring in all required libraries | section1
from database import get_db
from fastapi import APIRouter, Depends, HTTPException
from models import User, WorkoutPlan, WorkoutPlanExercise
from routers.users import get_current_user
from schemas import WorkoutPlanCreate, WorkoutPlanResponse
from sqlalchemy.orm import Session

router = APIRouter()

# Create Workout Plan - creates a new workout plan with exercises | section2
@router.post("/workout-plans", response_model=WorkoutPlanResponse)
def create_workout_plan(
    plan: WorkoutPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_plan = WorkoutPlan(
        user_id=current_user.id,
        name=plan.name,
        description=plan.description,
        day_of_week=plan.day_of_week
    )
    db.add(new_plan)
    db.commit()
    db.refresh(new_plan)

    for i, ex in enumerate(plan.exercises):
        plan_exercise = WorkoutPlanExercise(
            plan_id=new_plan.id,
            exercise_id=ex.exercise_id,
            sets=ex.sets,
            reps=ex.reps,
            rest_seconds=ex.rest_seconds,
            notes=ex.notes,
            order=ex.order or i + 1
        )
        db.add(plan_exercise)

    db.commit()
    db.refresh(new_plan)
    return new_plan

# Get All Plans - returns all workout plans for logged in user | section3
@router.get("/workout-plans")
def get_workout_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    plans = db.query(WorkoutPlan).filter(WorkoutPlan.user_id == current_user.id).all()
    return plans

# Get Single Plan - returns one workout plan by id | section4
@router.get("/workout-plans/{plan_id}")
def get_workout_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    plan = db.query(WorkoutPlan).filter(
        WorkoutPlan.id == plan_id,
        WorkoutPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return plan

# Delete Workout Plan - deletes a workout plan | section5
@router.delete("/workout-plans/{plan_id}")
def delete_workout_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    plan = db.query(WorkoutPlan).filter(
        WorkoutPlan.id == plan_id,
        WorkoutPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    db.delete(plan)
    db.commit()
    return {"message": "Plan deleted successfully"}