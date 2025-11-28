from sqlalchemy.orm import Session
from . import models
from passlib.context import CryptContext
from typing import Optional

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, username: str, password: str, is_admin: bool = False):
    hashed = pwd_context.hash(password)
    user = models.User(username=username, hashed_password=hashed, is_admin=is_admin)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)

def get_device_by_device_id(db: Session, device_id: str):
    return db.query(models.Device).filter(models.Device.device_id == device_id).first()

def create_device(db: Session, device, owner_id: Optional[int] = None):
    # Accept either a pydantic model (attrs) or dict-like
    name = getattr(device, "name", None) or device.get("name")
    device_id = getattr(device, "device_id", None) or device.get("device_id")
    meta = getattr(device, "meta", None) or device.get("meta", None)

    db_device = models.Device(
        name=name,
        device_id=device_id,
        meta=meta,
        owner_id=owner_id
    )
    db.add(db_device)
    db.commit()
    db.refresh(db_device)
    return db_device

def create_telemetry(db: Session, device, payload: dict):
    # device is a models.Device instance (from get_device_by_device_id)
    t = models.Telemetry(device_id=device.id, payload=payload)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

def create_alert(db: Session, device, msg: str, level: str = "critical"):
    alert = models.Alert(device_id=device.id, message=msg, level=level)
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert
