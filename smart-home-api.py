"""
Mock smart home API for documentation demonstration purposes using FastAPI and the Pydantic library.

This API manages smart home devices and automations with token-based authentication.
Created as a documentation portfolio piece with accompanying endpoint reference and conceptual docs.

Note: Python code written with assistance from Claude Sonnet.

Author: Anneliese Lira
Organization: Jade Path Docs
Developed: 2025-2026
"""

from fastapi import FastAPI, Header, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Smart Home API"}


# --- Request body models. Uses the Pydantic library. ---

class DeviceCreate(BaseModel):
    name: str
    device_type: str
    location: str | None = None


class DeviceStateUpdate(BaseModel):
    is_active: bool


class AutomationCreate(BaseModel):
    name: str
    trigger: str
    action: str
    priority: int = 0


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
    """Retrieve all devices.
    
    Returns:
        Array of devices with IDs. Information in each item also includes name, type, location, and state.
    """

    return {
        "devices": [
            {
                "id": 1,
                "name": "Living Room Light",
                "device_type": "light",
                "location": "Living Room",
                "is_active": True,
            },
            {
                "id": 2,
                "name": "Bedroom Thermostat",
                "device_type": "thermostat",
                "location": "Bedroom",
                "is_active": False,
            },
        ]
    }


@app.get("/devices/{device_id}")
def get_device(device_id: int):
    """Retrieve a device by ID.
    
    Args: 
        device_id: Unique identifier for a device.
       
    Returns:
        Device information including name, type, location, and state.
    """

    return {
        "id": device_id, 
        "name": "Living Room Light", 
        "device_type": "light", 
        "location": "Living Room",
        "is_active": True
    }


@app.post("/devices", status_code=status.HTTP_201_CREATED)
def create_device(device: DeviceCreate, authorization: str | None = Header(default=None)):
    """Create a device.
    
    Args: 
        device: Device information including name, type, and optional location.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns:
        Device with system-assigned ID and is_active set to False.

    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    # Mock auth check that just checks if "Bearer" exists; would normally be more robust
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": 3,
        "name": device.name,
        "device_type": device.device_type,
        "location": device.location,
        "is_active": False,        
    }


@app.put("/devices/{device_id}/state")
def update_device_state(device_id: int, update: DeviceStateUpdate, authorization: str | None = Header(default=None)):
    """Set device status.
    
    Args: 
        device_id: Unique identifier for a device.
        update: Updated active state for a device.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns:
        System-assigned ID and state of is_active.

    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": device_id,
        "is_active": update.is_active,
    }


@app.delete("/devices/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(device_id: int, authorization: str | None = Header(default=None)):
    """Delete a device.
    
    Args: 
        device_id: Unique identifier for a device.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns: 
        None (204 No Content)
        
    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return None


# --- Automations endpoint ---

@app.get("/automations")
def get_automations():
    """Retrieve all automations.
    
    Returns:
        Array of automations with IDs. Information in each item also includes name, trigger,
        action, priority, and state.
    """

    # Trigger and action stored as strings for engineering simplicity; production
    # systems would structure triggers/actions differently
    return {
        "automations": [
            {
                "id": 1,
                "name": "Sunset Lighting",
                "trigger": "sunset",
                "action": "turn on living room lights",
                "priority": 1,
                "enabled": True,
            },
            {
                "id": 2,
                "name": "Morning Thermostat",
                "trigger": "7:00 AM weekdays",
                "action": "set temperature to 70°F",
                "priority": 0,
                "enabled": False,
            },
        ]
    }


@app.get("/automations/{automation_id}")
def get_automation(automation_id: int):
    """Retrieve an automation by ID.
    
    Args: 
        automation_id: Unique identifier for an automation.
       
    Returns:
        Device information including name, trigger, action, priority, and state.
    """

    return {
        "id": automation_id,
        "name": "Sunset Lighting",
        "trigger": "sunset",
        "action": "turn on living room lights",
        "priority": 0,
        "enabled": True,
    }


@app.post("/automations", status_code=status.HTTP_201_CREATED)
def create_automation(automation: AutomationCreate, authorization: str | None = Header(default=None)):
    """Create an automation.
    
    Args: 
        automation: Device information including name, trigger, action, and optional priority.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns:
        Automation with system-assigned ID and enabled set to True.

    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": 3,
        "name": automation.name,
        "trigger": automation.trigger,
        "action": automation.action,
        "priority": automation.priority,
        "enabled": True,
    }


@app.put("/automations/{automation_id}")
def update_automation(automation_id: int, update: AutomationUpdate, authorization: str | None = Header(default=None)):
    """Set automation status.
    
    Args: 
        automation_id: Unique identifier for an automation.
        update: Updated active state for an automation.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns:
        System-assigned ID and state of enabled.

    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "id": automation_id,
        "enabled": update.enabled,        
    }


@app.delete("/automations/{automation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_automation(automation_id: int, authorization: str | None = Header(default=None)):
    """Delete an automation.
    
    Args: 
        automation_id: Unique identifier for an automation.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns: 
        None (204 No Content)
        
    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return None


# --- Users endpoint ---

@app.get("/users")
def get_users(authorization: str | None = Header(default=None)):
    """Retrieve all users.
    
    Args: 
        authorization: Bearer token in Authorization header for authentication.

    Returns:
        Array of users with IDs. Information in each item also includes username and email.
    
    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return {
        "users": [
            {
                "user_id": 1,
                "username": "admin",
                "email": "admin@smarthome.local",
            },
            {
                "user_id": 2,
                "username": "ashley",
                "email": "ashley@example.com",
            },
        ]
    }


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """Create a user.
    
    Args: 
        user: User information including username, email, and password.
       
    Returns:
        User with system-assigned ID.
    """

    return {
        "user_id": 3,
        "username": user.username,
        "email": user.email,
    }


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, authorization: str | None = Header(default=None)):
    """Delete a user.
    
    Args: 
        user_id: Unique identifier for a user.
        authorization: Bearer token in Authorization header for authentication.
       
    Returns: 
        None (204 No Content)
        
    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """

    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    
    return None


# --- Auth endpoint ---

@app.post("/auth/login")
def login(req: LoginRequest):
    """Returns authentication token for valid user login.
    
    Args: 
        req: User information including username and password.
       
    Returns: 
        Authentication token and system-assigned ID.
    """
    
    # Mock implementation: returns hardcoded token without validating credentials
    return {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9",
        "user_id": 1,
        "username": req.username,
    }


@app.post("/auth/logout")
def logout(authorization: str | None = Header(default=None)):
    """Log out user and invalidates access token.
    
    Args: 
        authorization: Bearer token in Authorization header for authentication.
       
    Raises:
        HTTPException: 401 if Authorization header is missing or invalid.
    """
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    # Mock implementation: does not actually invalidate token
    return {}
