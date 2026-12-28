from fastapi import FastAPI
from sqlalchemy import text
from apscheduler.schedulers.background import BackgroundScheduler
from app.consistency import check_consistency
from app.database import (
    SourceBase,
    ReportingBase,
    source_engine,
    reporting_engine
)
from app import models
from app.reports import router as reports_router
from app.etl import run_etl

app = FastAPI(
    title="E-commerce Reporting System",
    description="High-volume E-commerce Reporting API",
    version="1.0.0"
)

scheduler = BackgroundScheduler()


@app.on_event("startup")
def startup():
    SourceBase.metadata.create_all(bind=source_engine)
    ReportingBase.metadata.create_all(bind=reporting_engine)

    scheduler.add_job(
        run_etl,
        "interval",
        minutes=5,
        id="automatic_etl",
        replace_existing=True
    )

    scheduler.start()
    print("Automatic ETL Scheduler Started!")


@app.on_event("shutdown")
def shutdown():
    if scheduler.running:
        scheduler.shutdown()


app.include_router(reports_router)


@app.get("/")
def home():
    return {
        "message": "E-commerce Reporting System is running!",
        "status": "success"
    }



@app.get("/health")
def health():
    try:
        with source_engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        with reporting_engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "source_database": "connected",
            "reporting_database": "connected"
        }

    except Exception as e:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "message": str(e)
            }
        )


@app.get("/consistency")
def consistency_api():
    check_consistency()
    return {
        "status": "success",
        "message": "Consistency check completed. Check server logs."
    }