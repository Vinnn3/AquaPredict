# AquaPredict Local Laptop Runbook

This is the no-OCI path: backend and frontend run on your laptop, the app uses
SQLite for local storage, and Google Earth Engine can still be used for real
environmental data once authenticated.

## 1. Use the backend Python environment

This repo already includes a backend environment with the important packages
installed, including `earthengine-api`, `requests`, `reportlab`, and `xgboost`.
Use it for backend commands:

```powershell
.\modules\backend\env\Scripts\python.exe --version
```

If that environment is missing or broken, rebuild/install it:

```powershell
.\venv\Scripts\python.exe -m pip install -r modules\backend\requirements.txt
```

## 2. Authenticate Google Earth Engine

```powershell
.\modules\backend\env\Scripts\earthengine.exe authenticate
```

Then put your GEE project in `.env`:

```env
GEE_PROJECT=your-google-cloud-project-id
AQUAPREDICT_OFFLINE=false
```

If GEE is not authenticated yet, the backend still runs and falls back to
local/simulated features.

## 3. Initialize the local database

```powershell
.\modules\backend\env\Scripts\python.exe scripts\init_local_db.py
```

This creates and seeds:

```text
data\aquapredict_local.db
```

## 4. Start the backend

```powershell
cd modules\backend
.\env\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open:

```text
http://localhost:8000/api/docs
http://localhost:8000/health
```

## 5. Start the frontend

Open a second terminal:

```powershell
cd modules\frontend
npm.cmd run dev
```

Open:

```text
http://localhost:3000
```

## 6. Test predictions

Aquifer prediction:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/v1/predict/aquifer -Method Post -ContentType "application/json" -Body '{"location":{"lat":-1.2921,"lon":36.8219},"use_real_data":true}'
```

Precipitation model prediction:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/inference/predict -Method Post -ContentType "application/json" -Body '{"lat":-1.2921,"lon":36.8219,"date":"2026-05-03","model_name":"random_forest"}'
```

## What is local vs external

- Local: FastAPI backend, Next.js frontend, SQLite database, model artifacts.
- External data: Google Earth Engine, if authenticated.
- Not used: OCI deployment, Oracle Autonomous Database, OCI Object Storage.
