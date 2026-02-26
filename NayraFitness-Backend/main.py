# Imports - bring in fastapi and all required files | section1
import models
from database import Base, engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import exercises, logs, users, workouts

# Create Tables - creates all tables in PostgreSQL on startup | section2
Base.metadata.create_all(bind=engine)

# App Instance - creates the FastAPI app | section3
app = FastAPI(title="NayraFitness API", version="1.0.0")

# CORS - allows React Native app to talk to this API | section4
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root Endpoint - just to test if API is running | section5
@app.get("/")
def root():
    return {"message": "NayraFitness API is running 🚀"}

# Import and include routers | section6

app.include_router(users.router)
app.include_router(exercises.router)
app.include_router(exercises.router)
app.include_router(workouts.router)
app.include_router(logs.router)