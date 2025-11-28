from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, db

router = APIRouter()

@router.post("/ingest", response_model=schemas.TelemetryOut)
def ingest(payload: schemas.TelemetryIn, db: Session = Depends(db.get_db)):
    device = crud.get_device_by_device_id(db, payload.device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not registered")
    return crud.create_telemetry(db, device, payload.payload)
