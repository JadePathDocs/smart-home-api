from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Smart Home API"}


# --- Request body models (Pydantic) ---

class DeviceCreate(BaseModel):
    name: str
    device_type: str


class DeviceStateUpdate(BaseModel):
    is_active: bool


class AutomationCreate(BaseModel):
    name: str
    trigger: str
    action: str


class AutomationUpdate(BaseModel):
    enabled: bool


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


# --- Devices endpoint ---

@app.get("/devices")
def get_devices():
    return {
        "devices": [
            {"id": 1, "name": "Living Room Light", "device_type": "light", "is_active": True},
            {"id": 2, "name": "Bedroom Thermostat", "device_type": "thermostat", "is_active": False},
        ]
    }


@app.get("/devices/{device_id}")
def get_device(device_id: int):
    return {"id": device_id, "name": "Living Room Light", "device_type": "light", "is_active": True}


@app.post("/devices")
def create_device(device: DeviceCreate, authorization: str | None = Header(default=None)):
    # Mock auth check that just checks if "Bearer" exists; would normally be more robust
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": 3,
        "name": device.name,
        "device_type": device.device_type,
        "is_active": False,
        "message": "Device created successfully",
    }


@app.put("/devices/{device_id}/state")
def update_device_state(device_id: int, update: DeviceStateUpdate, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": device_id,
        "is_active": update.is_active,
        "message": "Device state updated successfully",
    }


@app.delete("/devices/{device_id}")
def delete_device(device_id: int, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": device_id,
        "message": "Device deleted successfully",
    }


# --- Automations endpoint ---

@app.get("/automations")
def get_automations():
    return {
        "automations": [
            {
                "id": 1,
                "name": "Sunset Lighting",
                "trigger": "sunset",
                "action": "turn on living room lights",
                "enabled": True,
            },
            {
                "id": 2,
                "name": "Morning Thermostat",
                "trigger": "7:00 AM weekdays",
                "action": "set temperature to 70°F",
                "enabled": False,
            },
        ]
    }


@app.get("/automations/{automation_id}")
def get_automation(automation_id: int):
    return {
        "id": automation_id,
        "name": "Sunset Lighting",
        "trigger": "sunset",
        "action": "turn on living room lights",
        "enabled": True,
    }


@app.post("/automations")
def create_automation(automation: AutomationCreate, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": 3,
        "name": automation.name,
        "trigger": automation.trigger,
        "action": automation.action,
        "enabled": True,
        "message": "Automation created successfully",
    }


@app.put("/automations/{automation_id}")
def update_automation(automation_id: int, update: AutomationUpdate, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": automation_id,
        "enabled": update.enabled,
        "message": "Automation updated successfully",
    }


@app.delete("/automations/{automation_id}")
def delete_automation(automation_id: int, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": automation_id,
         "message": "Automation deleted successfully",
    }


# --- Users endpoint ---

@app.get("/users")
def get_users(authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "users": [
            {"id": 1, "username": "admin", "email": "admin@smarthome.local", "role": "admin"},
            {"id": 2, "username": "ashley", "email": "ashley@example.com", "role": "user"},
        ]
    }


@app.post("/users")
def create_user(user: UserCreate):
    return {
        "id": 3,
        "username": user.username,
        "email": user.email,
        "role": "user",
        "message": "User account created successfully",
    }


@app.delete("/users/{user_id}")
def delete_user(user_id: int, authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": user_id,
         "message": "User deleted successfully",
    }


# --- Auth endpoint ---

@app.post("/auth/login")
def login(req: LoginRequest):
    return {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9",
        "user_id": 1,
        "username": req.username,
        "message": "Login successful",
    }


@app.post("/auth/logout")
def logout(authorization: str | None = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    return {"message": "Logout successful"}
