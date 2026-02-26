from pydantic import BaseModel

class RiskRequest(BaseModel):
    patient_id: str
    age: int
    systolic_pressure: float
    heart_rate: float

class RiskResponse(BaseModel):
    risk_score: float
    risk_level: str