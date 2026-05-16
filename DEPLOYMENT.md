# 🌐 Deployment Guide

Complete guide to deploying the Health & Nutrition API to production.

---

## **🎯 Currently Deployed On: Render.com**

**Service Name:** ZenHealth-App  
**Region:** Oregon (US-West)  
**Plan:** Free Tier  
**Status:** Auto-deployed from Git

---

## **📋 Render.com Deployment Setup**

### **Configuration File: `render.yaml`**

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

### **What Each Line Means:**

| Setting | Value | Explanation |
|---|---|---|
| `type` | web | Exposes HTTP endpoint |
| `name` | ZenHealth-App | Your service name in Render dashboard |
| `env` | python | Python runtime |
| `python_version` | 3.11 | Python version to use |
| `region` | oregon | Data center location (use closest to users) |
| `plan` | free | Free tier (auto-sleeps after 15 min inactivity) |
| `buildCommand` | pip install -r requirements.txt | Install dependencies |
| `startCommand` | uvicorn app:app --host 0.0.0.0 --port $PORT | Start the API |

---

## **🚀 Step-by-Step Deployment**

### **Step 1: Prepare Your Repository**

Ensure your GitHub/GitLab repo contains:
```
requirements.txt          ← List of dependencies
runtime.txt              ← Python version (3.11.9)
Procfile                 ← Alternative startup config
render.yaml              ← Render deployment config
app.py                   ← Main FastAPI app
models/                  ← Trained ML models
...
```

### **Step 2: Connect to Render**

1. Go to [render.com](https://render.com)
2. Sign up / Log in with your GitHub account
3. Click **New +** → **Web Service**
4. Select your repository
5. Click **Connect**

### **Step 3: Configure Render**

Render will auto-detect `render.yaml`. If it doesn't:

**Manual Configuration:**

| Field | Value |
|---|---|
| **Environment** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn app:app --host 0.0.0.0 --port $PORT` |
| **Instance Type** | Free |
| **Auto-Deploy on Push** | ✅ Enabled |

### **Step 4: Deploy**

1. Click **Create Web Service**
2. Render starts building (takes 2-3 minutes)
3. View logs in real-time
4. Once deployed, get your public URL

**Expected Logs:**
```
2026-02-24 10:30:45 Building Docker image...
2026-02-24 10:32:15 Installing pip packages...
2026-02-24 10:32:45 🔄  Loading models...
2026-02-24 10:32:50   ✓ obesity_risk        → Gradient Boosting
   ✓ diabetes_risk       → Gradient Boosting
   ✓ hypertension_risk   → Gradient Boosting
   ✓ bmi_category        → Random Forest
   ✓ badge_status        → Gradient Boosting
   ✓ calorie_target      → Ridge Regression
2026-02-24 10:32:55 ✅  All models ready.
2026-02-24 10:33:00 Uvicorn running on 0.0.0.0:10000
2026-02-24 10:33:05 ✅  Service deployed successfully!
```

### **Step 5: Test Your Deployment**

```bash
# Test health check
curl https://zenhealth-app.onrender.com/

# View API docs
# Open in browser: https://zenhealth-app.onrender.com/docs

# Make a prediction
curl -X POST https://zenhealth-app.onrender.com/predict/obesity-risk \
  -H "Content-Type: application/json" \
  -d '{
    "age": 30,
    "gender": "Male",
    "height_cm": 175,
    "weight_kg": 80,
    "activity_level": "Moderately Active",
    ...
  }'
```

---

## **🔧 Environment Variables**

### **Optional: Add Environment Variables**

In Render Dashboard → Service Settings → Environment:

```
PORT=8000
FIREBASE_ENABLED=true
LOG_LEVEL=info
```

### **Using in Code:**

```python
import os
from dotenv import load_dotenv

load_dotenv()

PORT = os.getenv("PORT", 8000)
FIREBASE_ENABLED = os.getenv("FIREBASE_ENABLED", "false") == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "info")
```

---

## **📦 File Size & Performance**

| Component | Size |
|---|---|
| `models/` (all .pkl files) | ~50 MB |
| `requirements.txt` | <1 KB |
| Total deployment | ~150-200 MB (with dependencies) |

**Build Time:** ~3 minutes  
**Cold Start (first request):** ~10 seconds  
**Warm requests:** <100 ms  

---

## **🔄 Auto-Deployment from Git**

Every time you push to main:

```bash
git add .
git commit -m "Update models or fix bugs"
git push origin main
```

Render will **automatically**:
1. ✅ Pull latest code
2. ✅ Install dependencies
3. ✅ Retrain/rebuild if needed
4. ✅ Deploy (0 downtime)

---

## **❌ Troubleshooting Deployments**

### **Issue 1: Build Fails**

**Error:** `pip install failed`  
**Solution:** Check `requirements.txt` syntax, ensure all packages are available

```bash
# Test locally first
pip install -r requirements.txt
```

### **Issue 2: Models Not Found**

**Error:** `FileNotFoundError: models/obesity_risk_best_model.pkl`  
**Solution:** 
- Ensure `models/` directory is tracked in Git
- If large files, consider using Git LFS
```bash
git lfs install
git lfs track "models/*.pkl"
git add .gitattributes
git push
```

### **Issue 3: Port Already in Use**

**Error:** `Address already in use: 0.0.0.0:8000`  
**Solution:** Render auto-assigns `$PORT`, don't hardcode port

✅ Correct:
```python
uvicorn app:app --port $PORT
```

❌ Wrong:
```python
uvicorn app:app --port 8000
```

### **Issue 4: Out of Memory**

**Error:** `MemoryError during model loading`  
**Solution:** Consider upgrading to paid tier (1 GB+ RAM)

### **Issue 5: Cold Start Slow**

**Issue:** First request takes 10+ seconds  
**Solution:** This is normal. Render:
- Spins down free tier after 15 min inactivity
- Can take 10-30 sec to wake up
- Use **paid tier** for better performance

### **Issue 6: CORS Errors**

**Error:** `Access to XMLHttpRequest blocked by CORS`  
**Solution:** Already enabled in `app.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## **📊 Monitoring & Logs**

### **View Logs in Render Dashboard:**

1. Go to your service in Render
2. Click **Logs** tab
3. Watch real-time output
4. Filter by date/time

### **Common Log Messages:**

```
✅ Models loaded successfully        → All good
⚠️  Warning: Slow model inference    → Performance issue
❌ Error loading model               → Retrain needed
```

---

## **🔐 Security**

### **Current Setup:**
- ✅ CORS enabled (for mobile/web clients)
- ✅ Input validation (Pydantic)
- ✅ No API key required (public endpoint)

### **Adding API Keys (Optional):**

```python
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

@app.post("/predict/obesity-risk")
async def predict_obesity(user: UserProfile, api_key: str = Depends(api_key_header)):
    if api_key != os.getenv("API_KEY"):
        raise HTTPException(status_code=403, detail="Invalid API key")
    ...
```

---

## **📱 Mobile Integration**

### **iOS/Android with Flutter/React Native:**

```dart
// Flutter example
final response = await http.post(
  Uri.parse('https://zenhealth-app.onrender.com/predict/all'),
  headers: {'Content-Type': 'application/json'},
  body: jsonEncode(userData),
);
```

### **Important:**
- API endpoint is **HTTPS** (secure)
- Handles **CORS** properly
- Works over **cellular & WiFi**

---

## **🔄 Continuous Integration**

### **GitHub Actions Workflow (Optional):**

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Render

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Render
        env:
          RENDER_DEPLOY_HOOK: ${{ secrets.RENDER_DEPLOY_HOOK }}
        run: curl $RENDER_DEPLOY_HOOK
```

---

## **📈 Scaling for Production**

### **Free Tier Limitations:**
- ⏰ Auto-suspends after 15 min inactivity
- 💾 Limited to 512 MB memory
- 📊 No built-in monitoring

### **Upgrade to Paid:**
- **Pro Plan** ($12/month)
  - Always-on service
  - 1 GB RAM
  - Advanced monitoring
  - Email support

- **Premium Plan** ($47/month)
  - 4 GB RAM
  - 100+ GB/month bandwidth
  - 99.95% SLA
  - Priority support

---

## **🎯 Deployment Checklist**

- [ ] All files committed to Git repo
- [ ] `requirements.txt` updated
- [ ] `runtime.txt` specifies Python 3.11.9
- [ ] `render.yaml` configured correctly
- [ ] `models/` directory contains trained models
- [ ] Tested locally with `uvicorn app:app --reload`
- [ ] GitHub repository connected to Render
- [ ] Auto-deploy enabled
- [ ] Health check passes (`GET /`)
- [ ] Can access Swagger docs (`GET /docs`)
- [ ] Test endpoint returns predictions (`POST /predict/all`)

---

## **🚀 Quick Deployment Links**

| Platform | Link |
|---|---|
| **Render** | https://render.com |
| **GitHub** | https://github.com |
| **API Docs** | https://zenhealth-app.onrender.com/docs |

---

**Last Updated:** February 24, 2026  
**Status:** Production Ready ✅
