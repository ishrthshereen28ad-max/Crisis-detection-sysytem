from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 🔹 Import your modules
from app.services.clustering import run_dbscan, create_events
from app.services.text_ai import classify_text
from app.database import SessionLocal, Report

# 🔹 FastAPI app
app = FastAPI()

# 🔹 Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔹 Request model (IMPORTANT: renamed)
class ReportRequest(BaseModel):
    lat: float
    lon: float
    text: str


# 🔹 Home API
@app.get("/")
def home():
    return {"message": "Crisis Detection API Running"}


# 🔹 Save report to database
@app.post("/report")
def create_report(report: ReportRequest):
    db = SessionLocal()

    # AI classification
    result = classify_text(report.text)
    print("AI RESULT:", result)

    # Ignore safe messages
    if result == "safe":
        db.close()
        return {"status": "ignored"}

    # Save to DB
    new_report = Report(
        lat=report.lat,
        lon=report.lon,
        text=report.text
    )

    db.add(new_report)
    db.commit()
    db.close()

    return {
        "status": "saved",
        "type": result
    }


# 🔹 Fetch reports from DB
def get_reports_from_db():
    db = SessionLocal()
    data = db.query(Report).all()
    db.close()

    return [
        {"lat": r.lat, "lon": r.lon, "text": r.text}
        for r in data
    ]


# 🔹 Map data API
@app.get("/map-data")
def get_map_data():
    reports = get_reports_from_db()

    # 🔴 FIX: handle empty case
    if not reports:
        return {
            "events": [],
            "total_reports": 0
        }

    labels = run_dbscan(reports)
    events = create_events(reports, labels)

    return {
        "events": events,
        "total_reports": len(reports)
    }