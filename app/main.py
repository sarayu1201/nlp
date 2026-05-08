import sqlite3
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.admin import admin_routes, evaluation_routes

app = FastAPI(title="AI-NLPS Exam Generation & Evaluation System")

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect("exam.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS results
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  exam_id TEXT, 
                  student_id TEXT, 
                  score REAL, 
                  grade TEXT,
                  details TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(admin_routes.router)
app.include_router(evaluation_routes.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to AI-NLPS Exam System API"}