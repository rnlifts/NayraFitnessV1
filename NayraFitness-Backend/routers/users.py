# Imports - bring in all required libraries and files | section1
from auth import (create_access_token, hash_password, verify_password,
                  verify_token)
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from models import BasicInfo, Diet, HealthHistory, User
from schemas import (BasicInfoCreate, BasicInfoResponse, DietCreate,
                     DietResponse, HealthHistoryCreate, HealthHistoryResponse,
                     UserCreate, UserLogin, UserResponse)
from sqlalchemy.orm import Session

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
router = APIRouter()

# Get Current User - gets logged in user from JWT token | section2
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    email = verify_token(token)
    if not email:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Register - creates new user account | section3
@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(user.password)
    new_user = User(name=user.name, email=user.email, password=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Login - logs in user and returns JWT token | section4
# Login - logs in user and returns JWT token | section4


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == form_data.username).first()
    if not db_user or not verify_password(form_data.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}

# Get Profile - returns logged in user profile | section5
@router.get("/profile", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user

# Save Basic Info - saves user basic info and training background | section6
@router.post("/basic-info", response_model=BasicInfoResponse)
def save_basic_info(info: BasicInfoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    basic_info = BasicInfo(user_id=current_user.id, **info.model_dump())
    db.add(basic_info)
    db.commit()
    db.refresh(basic_info)
    return basic_info

# Save Health History - saves user health and injury history | section7
@router.post("/health-history", response_model=HealthHistoryResponse)
def save_health_history(info: HealthHistoryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    health = HealthHistory(user_id=current_user.id, **info.model_dump())
    db.add(health)
    db.commit()
    db.refresh(health)
    return health

# Save Diet - saves user diet preferences | section8
@router.post("/diet", response_model=DietResponse)
def save_diet(info: DietCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    diet = Diet(user_id=current_user.id, **info.model_dump())
    db.add(diet)
    db.commit()
    db.refresh(diet)
    return diet