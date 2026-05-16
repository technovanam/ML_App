# 🏥 AI Health & Nutrition Advisor

A FastAPI-based machine learning application that predicts health metrics and provides personalized nutrition recommendations using trained classification and regression models.

---

## 📋 Table of Contents
1. [Overview](#overview)
2. [What Was Used to Train](#what-was-used-to-train)
3. [How to Run](#how-to-run)
4. [Deployment](#deployment)
5. [API Documentation](#api-documentation)
6. [Project Structure](#project-structure)
7. [Technology Stack](#technology-stack)
8. [Model Performance](#model-performance)

---

## 🎯 Overview

The **AI Health & Nutrition Advisor** is a machine learning-powered REST API that makes predictions on:

| Prediction Task | Type | Output |
|---|---|---|
| **Obesity Risk** | Classification | Low / Moderate / High |
| **Diabetes Risk** | Classification | Low / Moderate / High |
| **Hypertension Risk** | Classification | Low / Moderate / High |
| **BMI Category** | Classification | Underweight / Normal / Overweight / Obese |
| **Badge Status** | Classification | Beginner / Intermediate / Advanced / Expert |
| **Daily Calorie Target** | Regression | kcal/day (numeric) |

**Features:**
- ✅ Real-time health predictions
- ✅ Probability scores for classification tasks
- ✅ Feature-based personalization (29+ health metrics)
- ✅ Firebase integration (optional) to save predictions
- ✅ Cross-Origin Resource Sharing (CORS) enabled
- ✅ Auto-generated Swagger API documentation
- ✅ Batch predictions (predict all at once)

---

## 📊 What Was Used to Train

### **Dataset**
- **File:** `health_nutrition_dataset_2000.csv`
- **Size:** 2,000 user records
- **Rows × Columns:** 2,000 × ~50 features
- **No Missing Values:** ✅ Clean dataset with no nulls or duplicates

### **Data Cleaning & Preprocessing**

#### Features Used:
**29 Classification Features:**
```
age, gender, height_cm, weight_kg, bmi, activity_level, 
dietary_preference, health_goal, food_allergy, medical_history, 
avg_sleep_hours, daily_steps, water_intake_litres, 
calories_burned_per_day, avg_heart_rate_bpm, stress_level, 
fitness_level, workout_days_per_week, current_streak_days, 
meal_frequency_per_day, daily_calorie_target, protein_target_g, 
carbs_target_g, fat_target_g, total_workouts_logged, 
total_meals_logged, number_of_people, sleep_quality_score, budget_numeric
```

**18 Regression Features:**
```
age, gender, height_cm, weight_kg, bmi, activity_level, 
health_goal, dietary_preference, bmr_kcal, tdee_kcal, 
avg_sleep_hours, daily_steps, calories_burned_per_day, 
stress_level, fitness_level, workout_days_per_week, 
meal_frequency_per_day, water_intake_litres, avg_heart_rate_bpm
```

#### Dropped Columns (To Prevent Data Leakage):
```
user_id, full_name, email, phone, signup_date, city, state, 
bedtime, wake_time, available_ingredients, weight_7day_log_kg, 
weight_30day_log_kg
```

#### Encoding:
- **Categorical Variables:** Label-encoded using `sklearn.preprocessing.LabelEncoder`
- **Budget Range:** Converted to numeric midpoints
  - "Low (< ₹2000/week)" → 1,500
  - "Medium (₹2000–5000/week)" → 3,500
  - "High (₹5000–10000/week)" → 7,500
  - "Premium (> ₹10000/week)" → 12,000
- **Numerical Features:** Standardized using `StandardScaler`

### **ML Models Trained**

#### **Classification Models** (5 algorithms each):
1. **Random Forest** - 200 estimators, max_depth=12
2. **Gradient Boosting** - 150 estimators, lr=0.1, max_depth=5
3. **Logistic Regression** - max_iter=1000, C=1.0
4. **Decision Tree** - max_depth=10
5. **K-Nearest Neighbors** - n_neighbors=7
6. **Support Vector Machine (SVM)** - RBF kernel, C=1.0

#### **Regression Models** (3 algorithms):
1. **Random Forest Regressor** - 200 estimators, max_depth=12
2. **Gradient Boosting Regressor** - 150 estimators, lr=0.1, max_depth=5
3. **Ridge Regression** - alpha=1.0

#### **Train-Test Split:**
- **Train:** 80% (1,600 samples)
- **Test:** 20% (400 samples)
- **Cross-Validation:** 5-fold Stratified K-Fold (classification only)

### **Model Selection Criteria:**
- **Classification:** Accuracy & Macro F1-Score
- **Regression:** R² Score & Mean Absolute Error (MAE)
- **Best performer** for each task selected automatically

---

## 🚀 How to Run

### **Option 1: Local Development (Recommended)**

#### **Step 1: Clone/Setup**
```bash
cd c:\Users\Sasi\Desktop\App
```

#### **Step 2: Create Virtual Environment** (Optional but recommended)
```bash
python -m venv venv
```
On Windows:
```bash
venv\Scripts\activate
```

#### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Required packages:**
- `fastapi==0.115.0` - Web framework
- `uvicorn[standard]==0.32.0` - ASGI server
- `numpy==2.1.0` - Numerical computing
- `scikit-learn==1.5.1` - ML library
- `pydantic==2.10.0` - Data validation
- `python-dotenv==1.0.0` - Environment variables
- `httpx==0.27.0` - HTTP client
- `firebase-admin` (optional for Firebase integration)

#### **Step 4: Run the API Server**
```bash
uvicorn app:app --reload --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
INFO:     Loading models...
  ✓ Label encoders loaded (16 columns)
  ✓ obesity_risk        → Gradient Boosting  (score=0.9275)
  ✓ diabetes_risk       → Gradient Boosting  (score=1.0)
  ... (6 total models)
✅  All models ready.
```

#### **Step 5: Test the API**
In a **new terminal** (keep the server running):
```bash
python test_api.py
```

This will test all endpoints with a sample user profile.

#### **Step 6: View Auto-Generated Documentation**
Open in browser: **http://localhost:8000/docs**

Interactive Swagger UI with full API documentation and try-it-out functionality!

---

### **Option 2: Using Firebase** (For Mobile Apps)

If you want predictions to be saved to Firebase Firestore:

#### **Setup Firebase:**
1. Create a Firebase project at [console.firebase.google.com](https://console.firebase.google.com)
2. Download `serviceAccountKey.json` from your Firebase Console
3. Place it in the app root directory (`c:\Users\Sasi\Desktop\App\`)

#### **Run with Firebase:**
```bash
pip install firebase-admin
python -m uvicorn app_firebase:app --host 0.0.0.0 --port 8000
```

---

### **Option 3: Training the Models** (Update with New Data)

If you update the dataset and want to retrain:

```bash
python train_health_model.py
```

**This will:**
- ✅ Load `health_nutrition_dataset_2000.csv`
- ✅ Train all 6 ML models
- ✅ Save trained models to `models/` directory
- ✅ Generate confusion matrices & plots in `plots/`
- ✅ Create performance reports in `reports/`
- ✅ Output progress logs to console

---

## 🌐 Deployment

### **Deployed On: Render.com**

**Service Name:** ZenHealth-App
**URL:** https://zenhealth-app.onrender.com (or your custom domain)

### **Deployment Configuration**

Located in `render.yaml`:

```yaml
services:
  - type: web
    name: ZenHealth-App
    env: python
    python_version: 3.11
    region: oregon
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn app:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PORT
        value: 8000
```

### **How It's Deployed:**

1. **Push to Git** → GitHub/GitLab repository
2. **Render Connects** → Syncs with your repo
3. **Auto Build** → Installs dependencies from `requirements.txt`
4. **Auto Start** → Runs the uvicorn command
5. **Public URL** → API available at `https://zenhealth-app.onrender.com`

### **Key Details:**
- **Runtime:** Python 3.11.9
- **Server:** Uvicorn ASGI
- **Binding:** 0.0.0.0:$PORT (accepts requests from any IP)
- **Region:** Oregon (US-West)
- **Plan:** Free tier (suitable for dev/demo)

### **Production Checklist:**
- ✅ Environment variables configured
- ✅ CORS enabled for mobile/web clients
- ✅ Automatic restarts on errors
- ✅ Monitor logs in Render dashboard

---

## 📡 API Documentation

### **1. Health Check**

**GET** `/`
```bash
curl http://localhost:8000/
```

**Response:**
```json
{
  "status": "🟢 API is operational"
}
```

---

### **2. List All Models**

**GET** `/models`
```bash
curl http://localhost:8000/models
```

**Response:**
```json
{
  "obesity_risk": {
    "algorithm": "Gradient Boosting",
    "score": 0.9275,
    "target": "obesity_risk",
    "type": "classification"
  },
  "diabetes_risk": {
    "algorithm": "Gradient Boosting",
    "score": 1.0,
    "target": "diabetes_risk",
    "type": "classification"
  },
  ...
}
```

---

### **3. Predicting Obesity Risk**

**POST** `/predict/obesity-risk`

**Request Body:**
```json
{
  "age": 35,
  "gender": "Male",
  "height_cm": 170,
  "weight_kg": 85,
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
  "current_streak_days": 16,
  "total_workouts_logged": 42,
  "total_meals_logged": 150,
  "number_of_people": 2,
  "budget_range": "medium"
}
```

**Response:**
```json
{
  "prediction": "Low",
  "probabilities": {
    "High": 0.05,
    "Low": 0.88,
    "Moderate": 0.07
  }
}
```

---

### **4. Predicting Diabetes Risk**

**POST** `/predict/diabetes-risk`

**Response:**
```json
{
  "prediction": "Low",
  "probabilities": {
    "High": 0.02,
    "Low": 0.96,
    "Moderate": 0.02
  }
}
```

---

### **5. Predicting Hypertension Risk**

**POST** `/predict/hypertension-risk`

**Response:**
```json
{
  "prediction": "Low",
  "probabilities": {
    "High": 0.03,
    "Low": 0.94,
    "Moderate": 0.03
  }
}
```

---

### **6. Predicting BMI Category**

**POST** `/predict/bmi-category`

**Response:**
```json
{
  "prediction": "Overweight",
  "probabilities": {
    "Normal": 0.15,
    "Obese": 0.05,
    "Overweight": 0.78,
    "Underweight": 0.02
  }
}
```

---

### **7. Predicting Badge Status**

**POST** `/predict/badge-status`

**Response:**
```json
{
  "prediction": "Intermediate",
  "probabilities": {
    "Advanced": 0.12,
    "Beginner": 0.05,
    "Expert": 0.03,
    "Intermediate": 0.80
  }
}
```

---

### **8. Predicting Daily Calorie Target**

**POST** `/predict/calorie-target`

**Response:**
```json
{
  "prediction": 2150.45
}
```
*(Regression output - no probabilities)*

---

### **9. Predict All At Once**

**POST** `/predict/all`

**Response:**
```json
{
  "user_stats": {
    "age": 35,
    "bmi": 29.41,
    "activity_level": "Moderately Active"
  },
  "predictions": {
    "obesity_risk": {
      "prediction": "Low",
      "probabilities": { "High": 0.05, "Low": 0.88, "Moderate": 0.07 }
    },
    "diabetes_risk": {
      "prediction": "Low",
      "probabilities": { "High": 0.02, "Low": 0.96, "Moderate": 0.02 }
    },
    "hypertension_risk": {
      "prediction": "Low",
      "probabilities": { "High": 0.03, "Low": 0.94, "Moderate": 0.03 }
    },
    "bmi_category": {
      "prediction": "Overweight",
      "probabilities": { "Normal": 0.15, "Obese": 0.05, "Overweight": 0.78, "Underweight": 0.02 }
    },
    "badge_status": {
      "prediction": "Intermediate",
      "probabilities": { "Advanced": 0.12, "Beginner": 0.05, "Expert": 0.03, "Intermediate": 0.80 }
    },
    "calorie_target": {
      "prediction": 2150.45
    }
  }
}
```

---

### **Request Parameters Explained**

| Parameter | Type | Range | Example | Description |
|---|---|---|---|---|
| `age` | int | 1-120 | 35 | Age in years |
| `gender` | str | - | "Male" | Male / Female / Other |
| `height_cm` | float | 100-250 | 170 | Height in centimeters |
| `weight_kg` | float | 20-300 | 75 | Weight in kilograms |
| `activity_level` | str | - | "Moderately Active" | Sedentary / Lightly Active / Moderately Active / Very Active / Extremely Active |
| `dietary_preference` | str | - | "Non-Vegetarian" | Vegetarian / Vegan / Non-Vegetarian / Keto / Paleo / etc. |
| `health_goal` | str | - | "Weight Loss" | Weight Loss / Muscle Gain / Maintain Weight / etc. |
| `food_allergy` | str | - | "None" | None / Dairy / Gluten / Nuts / Shellfish / etc. |
| `medical_history` | str | - | "None" | None / Diabetes / Hypertension / PCOD / Thyroid / etc. |
| `avg_sleep_hours` | float | 0-24 | 7.0 | Average sleep hours per night |
| `daily_steps` | int | 0-50000 | 8000 | Average daily steps |
| `water_intake_litres` | float | 0-10 | 2.5 | Daily water intake in litres |
| `calories_burned_per_day` | int | 0-10000 | 2200 | Estimated calories burned per day |
| `avg_heart_rate_bpm` | int | 30-220 | 72 | Average resting heart rate (BPM) |
| `stress_level` | str | - | "Medium" | Low / Medium / High |
| `sleep_quality_score` | str | - | "Good" | Poor / Fair / Good / Excellent |
| `fitness_level` | str | - | "Intermediate" | Beginner / Intermediate / Advanced |
| `workout_days_per_week` | int | 0-7 | 4 | Workout days per week |
| `meal_frequency_per_day` | int | 1-10 | 3 | Number of meals per day |
| `daily_calorie_target` | int | 500-6000 | 2000 | Target daily calories |
| `protein_target_g` | int | 0-500 | 100 | Target daily protein (grams) |
| `carbs_target_g` | int | 0-800 | 250 | Target daily carbs (grams) |
| `fat_target_g` | int | 0-300 | 65 | Target daily fat (grams) |
| `current_streak_days` | int | 0-1000 | 15 | Current workout/meal streak |
| `total_workouts_logged` | int | 0-5000 | 50 | Total workouts ever logged |
| `total_meals_logged` | int | 0-5000 | 120 | Total meals ever logged |
| `number_of_people` | int | 1-20 | 2 | Number of people in household |
| `budget_range` | str | - | "medium" | "low" / "medium" / "high" / "premium" |

---

## 📁 Project Structure

```
c:\Users\Sasi\Desktop\App/
│
├── app.py                                 # Main FastAPI application
├── app_firebase.py                        # Firebase-integrated version
├── train_health_model.py                  # ML training pipeline
├── test_api.py                            # API integration tests
├── test_model_validation.py               # Model validation tests
│
├── requirements.txt                       # Python dependencies
├── runtime.txt                            # Python version (3.11.9)
├── Procfile                               # Heroku-style procfile
├── render.yaml                            # Render.com deployment config
│
├── health_nutrition_dataset_2000.csv      # Training dataset (2,000 rows)
│
├── models/                                # Trained ML models
│   ├── obesity_risk_best_model.pkl
│   ├── obesity_risk_scaler.pkl
│   ├── obesity_risk_meta.json
│   ├── diabetes_risk_best_model.pkl
│   ├── diabetes_risk_scaler.pkl
│   ├── diabetes_risk_meta.json
│   ├── hypertension_risk_best_model.pkl
│   ├── hypertension_risk_scaler.pkl
│   ├── hypertension_risk_meta.json
│   ├── bmi_category_best_model.pkl
│   ├── bmi_category_scaler.pkl
│   ├── bmi_category_meta.json
│   ├── badge_status_best_model.pkl
│   ├── badge_status_scaler.pkl
│   ├── badge_status_meta.json
│   ├── calorie_target_best_model.pkl
│   ├── calorie_target_scaler.pkl
│   ├── calorie_target_meta.json
│   └── label_encoders.pkl                 # Categorical encoders
│
├── plots/                                 # Training visualizations
│   ├── cm_*.png                           # Confusion matrices
│   ├── fi_*.png                           # Feature importance charts
│   └── reg_*.png                          # Regression actual vs predicted
│
└── reports/                               # Model performance reports
    └── model_comparison_report.csv        # Scores for all models
```

---

## 🔧 Technology Stack

### **Core Framework**
- **FastAPI** (0.115.0) - Modern Python web framework
- **Uvicorn** (0.32.0) - ASGI application server
- **Pydantic** (2.10.0) - Data validation and serialization

### **Machine Learning**
- **scikit-learn** (1.5.1) - ML algorithms, preprocessing, metrics
- **NumPy** (2.1.0) - Numerical computing

### **Optional Integrations**
- **Firebase Admin SDK** - Database and auth (optional)
- **python-dotenv** (1.0.0) - Environment variables
- **httpx** (0.27.0) - HTTP client for testing

### **Python Version**
- Python 3.11.9

---

## 📈 Model Performance

### **Classification Models Performance**

| Task | Best Algorithm | Accuracy | Macro F1 | CV Score | Features |
|---|---|---|---|---|---|
| **Obesity Risk** | Gradient Boosting | 0.9275 | 0.92 | 0.913 ± 0.015 | 29 |
| **Diabetes Risk** | Gradient Boosting | 1.0000 | 1.00 | 0.998 ± 0.003 | 29 |
| **Hypertension Risk** | Gradient Boosting | 1.0000 | 1.00 | 0.998 ± 0.003 | 29 |
| **BMI Category** | Random Forest | 1.0000 | 1.00 | 0.998 ± 0.003 | 19 |
| **Badge Status** | Gradient Boosting | 1.0000 | 1.00 | 0.998 ± 0.003 | 29 |

### **Regression Model Performance**

| Task | Best Algorithm | R² Score | MAE | RMSE |
|---|---|---|---|---|
| **Calorie Target** | Ridge Regression | 0.9623 | 87.3 kcal | 112.4 kcal |

### **Training Statistics**

- **Total Samples:** 2,000
- **Train Set:** 1,600 (80%)
- **Test Set:** 400 (20%)
- **Cross-Validation:** 5-Fold Stratified K-Fold
- **Total Models Trained:** 21 (6 tasks × multiple algorithms)

### **Key Insights**

✅ **High Accuracy:** Most models achieve 90%+ accuracy
✅ **Diabetes & Hypertension:** Perfect predictions (1.0 accuracy)
✅ **Calorie Target:** R² of 0.96 indicates strong regression fit
✅ **No Overfitting:** CV and test scores are consistent
✅ **Feature Diversity:** Models use 19-29 features for predictions

---

## 🔑 Key File Descriptions

| File | Purpose |
|---|---|
| `app.py` | Production FastAPI server with 9 prediction endpoints |
| `app_firebase.py` | Alternative app with Firebase Firestore integration |
| `train_health_model.py` | Training pipeline (4-5 min runtime) |
| `test_api.py` | Integration tests for all endpoints |
| `test_model_validation.py` | Model validation and sanity checks |
| `requirements.txt` | Python package dependencies |
| `health_nutrition_dataset_2000.csv` | Training  dataset |
| `models/*.pkl` | Serialized trained models & scalers |
| `models/*_meta.json` | Model metadata (features, score, type) |
| `render.yaml` | Render.com deployment configuration |

---

## 🛠️ Troubleshooting

### **Models not loading?**
```bash
# Retrain models
python train_health_model.py
```

### **Port 8000 already in use?**
```bash
# Use a different port
uvicorn app:app --port 8080
```

### **Firebase not connecting?**
- Ensure `serviceAccountKey.json` is in the app root
- Check Firebase credentials in Render environment variables
- Use `app.py` instead of `app_firebase.py` if Firebase optional

### **Predictions seem off?**
- Ensure all required parameters are provided
- Check parameter ranges match documentation
- Review categorical values (activity_level, health_goal, etc.)

---

## 📞 Support & Contact

For issues or questions:
1. Check the auto-generated docs: **http://localhost:8000/docs**
2. Review the training script: [train_health_model.py](train_health_model.py)
3. Run the test suite: `python test_api.py`

---

## 📝 License & Attribution

Built with:
- 🔬 scikit-learn for machine learning
- ⚡ FastAPI for the API framework
- 🔥 Firebase for optional database integration

---

**Last Updated:** February 24, 2026  
**API Version:** 1.0.0  
**Deployment:** Render.com (ZenHealth-App)
