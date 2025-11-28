from fastapi import FastAPI
from .db import Base, engine
from .routers import devices, telemetry
from .mqtt_consumer import start_mqtt

# create tables (dev convenience; use migrations in production)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="IoT Telemetry Backend")

app.include_router(devices.router, prefix="/devices", tags=["Devices"])
app.include_router(telemetry.router, prefix="/telemetry", tags=["Telemetry"])

@app.get("/")
def root():
    return {"message": "IoT Telemetry Backend Running"}

@app.on_event("startup")
def startup_event():
    try:
        start_mqtt()
    except Exception as e:
        print("Failed to start MQTT consumer:", e)

