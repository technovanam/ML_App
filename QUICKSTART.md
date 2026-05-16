# 🚀 Quick Start Guide

Get the API running in 5 minutes!

## **Step 1: Install Dependencies (1 min)**
```bash
cd c:\Users\Sasi\Desktop\App
pip install -r requirements.txt
```

## **Step 2: Start the Server (1 min)**
```bash
uvicorn app:app --reload --port 8000
```

✅ You should see:
```
🔄  Loading models...
  ✓ obesity_risk        → Gradient Boosting  (score=0.9275)
  ✓ diabetes_risk       → Gradient Boosting  (score=1.0)
  ✓ hypertension_risk   → Gradient Boosting  (score=1.0)
  ✓ bmi_category        → Random Forest      (score=1.0)
  ✓ badge_status        → Gradient Boosting  (score=1.0)
  ✓ calorie_target      → Ridge Regression  (score=0.9623)
✅  All models ready.

INFO:     Uvicorn running on http://127.0.0.1:8000
```

## **Step 3: Test in Browser (1 min)**
Open: **http://localhost:8000/docs**

Swagger UI will load with all endpoints ready to test!

## **Step 4: Test All Endpoints (1 min)**
In a **new terminal**:
```bash
python test_api.py
```

## **Step 5: Make Your First Prediction (1 min)**

### Using Python:
```python
import requests
import json

BASE_URL = "http://localhost:8000"

user_data = {
    "age": 30,
    "gender": "Male",
    "height_cm": 175,
    "weight_kg": 80,
    "activity_level": "Moderately Active",
    "dietary_preference": "Non-Vegetarian",
    "health_goal": "Weight Loss",
    "food_allergy": "None",
    "medical_history": "None",
    "avg_sleep_hours": 7.0,
    "daily_steps": 8000,
    "water_intake_litres": 2.5,
    "calories_burned_per_day": 2200,
    "avg_heart_rate_bpm": 72,
    "stress_level": "Medium",
    "sleep_quality_score": "Good",
    "fitness_level": "Intermediate",
    "workout_days_per_week": 4,
    "meal_frequency_per_day": 3,
    "current_streak_days": 10,
    "total_workouts_logged": 30,
    "total_meals_logged": 100,
    "number_of_people": 2,
    "budget_range": "medium"
}

# Predict obesity risk
response = requests.post(
    f"{BASE_URL}/predict/obesity-risk",
    json=user_data
)

result = response.json()
print(f"Obesity Risk: {result['prediction']}")
print(f"Confidence: {result['probabilities']}")
```

## **Available Endpoints**

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Health check |
| `/models` | GET | List all model info |
| `/predict/obesity-risk` | POST | Predict obesity risk |
| `/predict/diabetes-risk` | POST | Predict diabetes risk |
| `/predict/hypertension-risk` | POST | Predict hypertension risk |
| `/predict/bmi-category` | POST | Predict BMI category |
| `/predict/badge-status` | POST | Predict achievement badge |
| `/predict/calorie-target` | POST | Predict daily calorie target |
| `/predict/all` | POST | Get all 6 predictions |
| `/docs` | GET | Interactive API docs (Swagger) |
| `/redoc` | GET | API documentation (ReDoc) |

## **What You're Using**

- **2,000** training samples
- **6** ML models (5 classifiers + 1 regressor)
- **29-19** input features per task
- **Up to 100%** accuracy on some predictions

## **Next Steps**

1. **Check README.md** for detailed documentation
2. **Review DEPLOYMENT.md** for production setup
3. **Read MODEL_DETAILS.md** for ML insights

Enjoy! 🎉
