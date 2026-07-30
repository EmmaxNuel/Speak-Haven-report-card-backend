from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes.report_card import router as report_card_router
from app.routes.attendance import router as attendance_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Report Card API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(report_card_router, prefix="/api", tags=["report-card"])
app.include_router(attendance_router, prefix="/api", tags=["attendance"])

@app.get("/api/health")
def health_check():
    return {"status": "ok"}
