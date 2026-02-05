from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Claim Risk API")

class Claim(BaseModel):
    claim_id: int
    patient_age: int
    claim_amount: float
    hospital_type: str

@app.get("/")
def home():
    return {"message": "Claim Risk API is running"}

@app.post("/assess-risk")
def assess_risk(claim: Claim):
    if claim.claim_amount > 100000:
        risk = "High"
    elif claim.claim_amount > 50000:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "claim_id": claim.claim_id,
        "risk_level": risk
    }
