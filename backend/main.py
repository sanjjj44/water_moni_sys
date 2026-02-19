from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import WaterBody, Report, Feedback
from . import database

app = FastAPI(title="Water Monitor Backend")

# CORS setup for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Water Monitor API is running"}

@app.get("/api/water-bodies", response_model=list[WaterBody])
def get_water_bodies():
    return database.get_water_bodies()

@app.post("/api/reports")
def submit_report(report: Report):
    success = database.add_report(report)
    if success:
        return {"status": "success", "message": "Report submitted"}
    raise HTTPException(status_code=500, detail="Failed to save report")

@app.get("/api/reports", response_model=list[Report])
def get_reports():
    return database.get_reports()

@app.post("/api/feedback")
def submit_feedback(feedback: Feedback):
    success = database.add_feedback(feedback)
    if success:
        return {"status": "success", "message": "Feedback submitted"}
    raise HTTPException(status_code=500, detail="Failed to save feedback")

@app.get("/api/feedback", response_model=list[Feedback])
def get_feedback():
    return database.get_feedback()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
