# Imports - bring in all required libraries | section1
from database import get_db
from fastapi import APIRouter, Depends, HTTPException
from models import User, WorkoutLog, WorkoutSetLog
from routers.users import get_current_user
from schemas import WorkoutLogCreate, WorkoutLogResponse
from sqlalchemy.orm import Session

router = APIRouter()

# Log Workout - creates a new workout log with sets | section2
@router.post("/logs", response_model=WorkoutLogResponse)
def log_workout(
    log: WorkoutLogCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_log = WorkoutLog(
        user_id=current_user.id,
        plan_id=log.plan_id,
        date=log.date,
        duration_minutes=log.duration_minutes,
        notes=log.notes
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)

    for s in log.sets:
        set_log = WorkoutSetLog(
            log_id=new_log.id,
            exercise_id=s.exercise_id,
            set_number=s.set_number,
            weight_kg=s.weight_kg,
            reps_completed=s.reps_completed,
            rpe=s.rpe,
            rest_seconds=s.rest_seconds
        )
        db.add(set_log)

    db.commit()
    db.refresh(new_log)
    return new_log

# Get All Logs - returns all workout logs for logged in user | section3
@router.get("/logs")
def get_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    logs = db.query(WorkoutLog).filter(WorkoutLog.user_id == current_user.id).all()
    return logs

# Get Single Log - returns one workout log by id | section4
@router.get("/logs/{log_id}")
def get_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    log = db.query(WorkoutLog).filter(
        WorkoutLog.id == log_id,
        WorkoutLog.user_id == current_user.id
    ).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log

# Get Logs By Exercise - returns all logs for a specific exercise | section5
@router.get("/logs/exercise/{exercise_id}")
def get_logs_by_exercise(
    exercise_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sets = db.query(WorkoutSetLog).join(WorkoutLog).filter(
        WorkoutLog.user_id == current_user.id,
        WorkoutSetLog.exercise_id == exercise_id
    ).all()
    return sets

# Get Progress - returns progress for a specific exercise | section6
@router.get("/progress/{exercise_id}")
def get_progress(
    exercise_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sets = db.query(WorkoutSetLog).join(WorkoutLog).filter(
        WorkoutLog.user_id == current_user.id,
        WorkoutSetLog.exercise_id == exercise_id
    ).order_by(WorkoutLog.date).all()

    if not sets:
        return {"message": "No data found for this exercise"}

    # Best set ever
    best_set = max(sets, key=lambda s: (s.weight_kg or 0) * s.reps_completed)

    # Group by date
    progress_by_date = {}
    for s in sets:
        date = s.log.date
        if date not in progress_by_date:
            progress_by_date[date] = {"date": date, "max_weight": 0, "total_volume": 0, "sets": 0}
        progress_by_date[date]["max_weight"] = max(progress_by_date[date]["max_weight"], s.weight_kg or 0)
        progress_by_date[date]["total_volume"] += (s.weight_kg or 0) * s.reps_completed
        progress_by_date[date]["sets"] += 1

    return {
        "exercise_id": exercise_id,
        "total_sets_logged": len(sets),
        "best_set": {
            "weight_kg": best_set.weight_kg,
            "reps": best_set.reps_completed,
            "date": best_set.log.date
        },
        "progress_over_time": list(progress_by_date.values())
    }

# Get Workout Summary - returns overall workout stats | section7
@router.get("/progress/summary")
def get_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    logs = db.query(WorkoutLog).filter(WorkoutLog.user_id == current_user.id).all()
    total_sets = db.query(WorkoutSetLog).join(WorkoutLog).filter(WorkoutLog.user_id == current_user.id).count()

    return {
        "total_workouts": len(logs),
        "total_sets_logged": total_sets,
        "workout_dates": [log.date for log in logs]
    }