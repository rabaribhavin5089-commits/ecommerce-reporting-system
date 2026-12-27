from app.database import source_engine, reporting_engine

try:
    with source_engine.connect() as conn:
        print("Source Database Connected Successfully!")

    with reporting_engine.connect() as conn:
        print("Reporting Database Connected Successfully!")

except Exception as e:
    print("Database Connection Failed:", e)