from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, db

router = APIRouter()

@router.post("/register", response_model=schemas.DeviceOut)
def register_device(device: schemas.DeviceCreate, db: Session = Depends(db.get_db)):
    existing = crud.get_device_by_device_id(db, device.device_id)
    if existing:
        raise HTTPException(status_code=400, detail="Device already exists")
    return crud.create_device(db, device)
