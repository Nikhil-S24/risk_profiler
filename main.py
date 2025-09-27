import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

AI_API_KEY = os.getenv("AI_API_KEY")
AI_API_URL = "https://api.pagaar.ai/v1/chat/completions"

class Survey(BaseModel):
    age: int
    smoker: bool
    exercise: str
    diet: str

app = FastAPI()

def get_risk_profile(survey_data: Survey):
    score = 0
    factors = []
    
    if survey_data.smoker:
        score += 30
        factors.append("smoking")

    if survey_data.exercise == "rarely":
        score += 25
        factors.append("low exercise")

    if survey_data.diet == "high sugar":
        score += 20
        factors.append("poor diet")
    
    level = "low"
    if score > 60:
        level = "high"
    elif score > 30:
        level = "medium"

    return {"factors": factors, "score": score, "level": level}

def get_ai_tips(profile: dict) -> List[str]:
    if not AI_API_KEY:
        return ["AI service is not configured."]

    prompt = (
        f"A person has these health risk factors: {', '.join(profile['factors'])}. "
        f"Their risk level is '{profile['level']}'. "
        "Generate exactly 3 short, actionable health tips. "
        "Return as a simple comma-separated list."
    )
    
    headers = {
        "Authorization": f"Bearer {AI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 100
    }

    try:
        response = requests.post(AI_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        text = response.json()["choices"][0]["message"]["content"]
        tips = [tip.strip() for tip in text.split(',')]
        return tips
    except Exception as e:
        print(f"API Error: {e}")
        return ["AI tips are currently unavailable."]

@app.post("/profile")
def create_profile(survey: Survey):
    risk_profile = get_risk_profile(survey)
    tips = get_ai_tips(risk_profile)
    
    final_response = {
        "risk_level": risk_profile["level"],
        "factors": risk_profile["factors"],
        "recommendations": tips,
        "status": "ok"
    }
    
    return final_response