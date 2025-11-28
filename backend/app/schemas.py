from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

# ---------- DEVICE SCHEMAS ----------

class DeviceCreate(BaseModel):
    name: str
    device_id: str
    meta: Optional[Dict[str, Any]] = None

class DeviceOut(BaseModel):
    id: int
    name: str
    device_id: str
    meta: Optional[Dict[str, Any]] = None

    class Config:
        orm_mode = True

# ---------- TELEMETRY SCHEMAS ----------

class TelemetryIn(BaseModel):
    device_id: str
    payload: Dict[str, Any]

class TelemetryOut(BaseModel):
    id: int
    device_id: int        # device primary key (matches DB)
    payload: Dict[str, Any]
    timestamp: datetime

    class Config:
        orm_mode = True
