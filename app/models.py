from pydantic import BaseModel

class AppointmentCreate(BaseModel):
    patient_name: str
    doctor_name: str
    appointment_date: str
    appointment_time: str
    reason: str

class AppointmentUpdate(BaseModel):
    patient_name: str | None = None
    doctor_name: str | None = None
    appointment_date: str | None = None
    appointment_time: str | None = None
    reason: str | None = None

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    token: str
    token_type: str
    role: str