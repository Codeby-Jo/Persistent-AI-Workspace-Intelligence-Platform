from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from summary_engine import generate_daily_summary

from meeting_engine import (
    add_meeting,
    get_meetings
)

from live_feed import process_activity
from ai_engine import ask_ai
from company_memory import get_full_context
from project_state_engine import get_project_state

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home Route
@app.get("/")
def home():

    return {
        "message": "AI Workspace Intelligence Running"
    }


# Add Live Activity
@app.post("/add-activity")
async def add_activity(data: dict):

    activity = data.get("activity")

    result = process_activity(activity)

    return {
        "message": "Workspace updated successfully",
        "result": result
    }


# Get Full Workspace Context
@app.get("/workspace-context")
async def workspace_context():

    return {
        "context": get_full_context()
    }


# Get Live Project State
@app.get("/project-state")
async def project_state():

    return get_project_state()


# Ask AI Assistant
@app.post("/ask-ai")
async def ai_chat(data: dict):

    question = data.get("question")

    answer = ask_ai(question)

    return {
        "answer": answer
    }
# ADD MEETING NOTES
@app.post("/add-meeting")
async def meeting(data: dict):

    title = data.get("title")

    notes = data.get("notes")

    result = add_meeting(title, notes)

    return {
        "message": "Meeting stored successfully",
        "meeting": result
    }
# GET MEETINGS
@app.get("/meetings")
async def meetings():

    return get_meetings()
@app.get("/daily-summary")
async def daily_summary():

    summary = generate_daily_summary()

    return {
        "summary": summary
    }