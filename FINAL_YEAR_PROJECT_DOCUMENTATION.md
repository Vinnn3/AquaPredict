# AquaPredict: Geospatial AI for Aquifer Prediction and Groundwater Decision Support

## Final Year Project Documentation

**Programme:** ACS 400 Final Project  
**Student Name:** [Insert Your Name]  
**Registration Number:** [Insert Registration Number]  
**Institution:** [Insert Institution Name]  
**Supervisor/Lecturer:** [Insert Supervisor/Lecturer Name]  
**Project Title:** AquaPredict: Geospatial AI for Aquifer Prediction and Groundwater Decision Support  
**Pilot Region:** Kenya  
**Date:** [Insert Submission Date]

---

## Abstract

AquaPredict is a geospatial artificial intelligence decision-support system designed to assist in aquifer prediction and groundwater planning. The system integrates satellite-based environmental data, machine learning inference, an interactive web interface, a backend API, and local database persistence. Users can select a geographic location on a map, request aquifer analysis, view prediction confidence, inspect environmental datasets, and review analytics and reports generated from stored prediction records.

The system uses Google Earth Engine as the primary source of geospatial and remote-sensing data, including precipitation, elevation, temperature, vegetation index, and land-cover datasets. The backend is implemented with FastAPI, while the frontend is implemented using Next.js, React, TypeScript, Tailwind CSS, Leaflet maps, and Recharts. For local demonstration and portability, SQLite is used as the database layer. The system architecture can later be adapted to cloud databases such as Oracle Autonomous Database or PostgreSQL for production deployment.

AquaPredict does not replace field hydrogeological surveys. Instead, it supports early-stage decision-making by identifying promising groundwater zones and helping planners, researchers, and water-resource stakeholders prioritize locations for further investigation.

---

## Table of Contents

1. Introduction  
2. Problem Statement  
3. Project Objectives  
4. Justification  
5. Scope of the Project  
6. Literature Review  
7. Methodology  
8. System Analysis and Design  
9. Database Design  
10. Implementation  
11. System Testing and Validation  
12. System Demonstration Guide  
13. Challenges and Solutions  
14. Limitations  
15. Future Enhancements  
16. Conclusion  
17. References  
18. Appendices  

---

# 1. Introduction

## 1.1 Background

Access to reliable groundwater resources is essential for domestic use, agriculture, livestock, industry, and long-term water security. In many regions, including parts of Kenya, surface water is unevenly distributed and seasonal. Groundwater is therefore a critical resource, especially in arid and semi-arid areas.

Traditional groundwater exploration often depends on geological surveys, borehole records, geophysical investigations, and expert field interpretation. While these methods are valuable, they can be expensive, time-consuming, and difficult to scale across large regions. Recent advances in remote sensing, cloud geospatial platforms, and machine learning make it possible to perform preliminary groundwater-potential screening over wider areas.

AquaPredict uses this opportunity by combining satellite-derived environmental indicators with machine learning and interactive web-based decision support.

## 1.2 Project Overview

AquaPredict is a web-based geospatial AI system for aquifer prediction and groundwater decision support. It provides:

- An interactive map interface for selecting locations.
- Google Earth Engine integration for environmental data access.
- Backend APIs for aquifer prediction, precipitation inference, recharge forecasting, analytics, settings, and data preview.
- Machine learning model services for prediction.
- A local SQLite database for storing weather records, model metadata, prediction outputs, and logs.
- Analytics dashboards and report-generation workflows.

## 1.3 Target Users

The system is intended for:

- Water-resource planners.
- Researchers and students.
- Hydrogeology teams.
- County or regional water departments.
- NGOs working on water access.
- Decision-makers who need preliminary groundwater screening.

---

# 2. Problem Statement

Groundwater discovery and aquifer assessment remain difficult in many regions because hydrogeological fieldwork is expensive, technical, and time-consuming. In areas affected by water scarcity, planners need fast and affordable tools to identify promising groundwater zones before committing resources to field surveys or drilling.

Existing manual approaches may not easily integrate large-scale satellite data, machine learning predictions, historical climate patterns, and user-friendly visualization. As a result, groundwater planning can be slow, fragmented, and dependent on limited local records.

The problem addressed by AquaPredict is:

> How can satellite data, geospatial analysis, machine learning, and web-based visualization be combined into a practical decision-support system for identifying potential aquifer zones?

---

# 3. Project Objectives

## 3.1 Main Objective

To design and implement a geospatial AI decision-support system for aquifer prediction and groundwater analysis using satellite-derived environmental features, machine learning, and an interactive web interface.

## 3.2 Specific Objectives

1. To develop an interactive frontend interface for selecting locations and viewing groundwater prediction results.
2. To integrate Google Earth Engine datasets for environmental and geospatial feature access.
3. To implement backend APIs for prediction, dataset preview, analytics, settings, reporting, and model management.
4. To use machine learning models for aquifer and precipitation-related prediction tasks.
5. To store prediction records, model metadata, and weather information in a local SQLite database.
6. To generate analytics and report views that support decision-making.
7. To demonstrate an end-to-end workflow from location selection to prediction, database capture, analytics, and reporting.

---

# 4. Justification

AquaPredict is justified by the growing need for data-driven water-resource planning. Groundwater exploration benefits from the integration of multiple environmental indicators such as rainfall, elevation, slope, vegetation, land cover, and temperature. These variables are increasingly available through satellite platforms such as Google Earth Engine.

The project is valuable because it:

- Supports early-stage groundwater screening.
- Reduces reliance on expensive preliminary field surveys.
- Makes geospatial AI accessible through a web interface.
- Provides a repeatable prediction workflow.
- Stores results for future analytics and reporting.
- Can be extended with borehole records and field validation data.
- Demonstrates practical integration of frontend, backend, database, remote sensing, and machine learning modules.

For a final-year computing project, AquaPredict is also justified because it demonstrates full-stack system development, API integration, data engineering, machine learning inference, geospatial processing, database design, and user-facing visualization.

---

# 5. Scope of the Project

## 5.1 Included in Scope

The project includes:

- Interactive map-based user interface.
- Aquifer prediction workflow.
- Precipitation prediction/inference workflow.
- Recharge forecasting workflow.
- Google Earth Engine dataset preview.
- FastAPI backend services.
- SQLite local database.
- Analytics dashboard.
- Reports page.
- Settings and model management interface.
- Local deployment on a laptop for demonstration.

## 5.2 Outside Current Scope

The current version does not fully include:

- Real-time borehole sensor integration.
- Automated field validation.
- User authentication and access roles.
- Production-scale cloud deployment.
- Official drilling authorization or regulatory approval.
- Complete replacement of professional hydrogeological surveys.

---

# 6. Literature Review

## 6.1 Groundwater and Aquifer Mapping

Groundwater is one of the most important freshwater sources globally. Aquifer mapping helps identify zones where groundwater may be stored and extracted. Traditional aquifer mapping uses geological maps, borehole logs, geophysical surveys, and field measurements. These methods are accurate when properly conducted but can be expensive and limited in spatial coverage.

## 6.2 Remote Sensing for Groundwater Studies

Remote sensing provides large-scale environmental information that can support groundwater-potential mapping. Variables such as rainfall, vegetation, elevation, slope, drainage, land cover, and temperature influence groundwater recharge and storage. Satellite-based data helps identify patterns that are difficult to observe through ground surveys alone.

## 6.3 Google Earth Engine

Google Earth Engine is a cloud-based geospatial analysis platform that provides access to large remote-sensing datasets and computational tools. AquaPredict uses Earth Engine to access datasets such as CHIRPS precipitation, ERA5 climate data, SRTM elevation, Sentinel-2 vegetation indices, and ESA WorldCover land-cover classification.

## 6.4 Machine Learning in Geospatial Prediction

Machine learning methods are useful for modelling non-linear relationships between environmental features and groundwater potential. Models such as XGBoost and Random Forest can learn complex interactions among rainfall, terrain, land cover, and vegetation features. Linear Regression may also be used as a simple baseline for comparison and interpretability.

## 6.5 Decision-Support Systems

A decision-support system helps users interpret data and make informed choices. AquaPredict is not designed to make final drilling decisions. Instead, it supports screening by identifying locations that may deserve further hydrogeological investigation.

---

# 7. Methodology

The project follows a combined software-engineering and data-science methodology.

## 7.1 Requirement Analysis

Functional and non-functional requirements were identified from the project problem area. Key needs included map interaction, prediction, data preview, backend APIs, database storage, and reporting.

## 7.2 Data Source Identification

Relevant geospatial data sources were identified from Google Earth Engine:

- CHIRPS for precipitation.
- ERA5 for climate and temperature.
- SRTM for elevation and terrain.
- Sentinel-2 for NDVI and vegetation condition.
- ESA WorldCover for land-cover classification.

## 7.3 System Design

The system was designed as a multi-layer architecture:

- Frontend layer.
- API/backend layer.
- Service layer.
- Data/model layer.

## 7.4 Data Ingestion

The data-ingestion module is responsible for interacting with Google Earth Engine and retrieving environmental datasets.

## 7.5 Preprocessing

Preprocessing includes data cleaning, missing value handling, normalization, spatial alignment, and temporal alignment.

## 7.6 Feature Engineering

Feature engineering converts raw environmental data into model-ready variables. Examples include:

- Elevation.
- Slope.
- Topographic Wetness Index.
- Precipitation features.
- Temperature features.
- NDVI.
- Land cover.
- Lag precipitation.
- Rolling precipitation averages.
- Seasonal date encodings.

## 7.7 Model Inference

The system supports multiple machine learning approaches:

- XGBoost as the primary deployed model.
- Random Forest as a comparative non-linear model.
- Linear Regression as an interpretable baseline.

## 7.8 Implementation and Testing

The system was implemented using Next.js for the frontend and FastAPI for the backend. Testing involved API calls, health checks, GEE authentication checks, database creation, prediction tests, and frontend navigation tests.

---

# 8. System Analysis and Design

## 8.1 Context Diagram

```mermaid
flowchart LR
    User[User / Researcher / Water Planner]
    System[AquaPredict System]
    GEE[Google Earth Engine]
    DB[(Local SQLite Database)]
    Models[ML Model Artifacts]
    Reports[Analytics and Reports]

    User -->|Selects location / views results| System
    System -->|Requests satellite data| GEE
    GEE -->|Environmental features| System
    System -->|Loads model| Models
    Models -->|Prediction output| System
    System -->|Stores predictions and metadata| DB
    DB -->|Historical records / analytics source| System
    System -->|Dashboards and reports| Reports
    Reports -->|Decision support output| User
```

## 8.2 System Architecture

```mermaid
flowchart TB
    subgraph Frontend[Frontend Layer]
        Dashboard[Dashboard and Map]
        Datasets[Datasets Page]
        Analytics[Analytics Page]
        Reports[Reports Page]
        Settings[Settings Page]
    end

    subgraph API[FastAPI Backend Layer]
        Health[Health Endpoint]
        Prediction[Prediction APIs]
        Preview[Data Preview APIs]
        AnalyticsAPI[Analytics APIs]
        Export[Export APIs]
    end

    subgraph Services[Service Layer]
        GEEService[GEE Service]
        ModelService[Model Service]
        Inference[Inference Pipeline]
        DBService[Local DB Service]
        ExportService[Export/Report Service]
    end

    subgraph Data[Data and Model Layer]
        SQLite[(SQLite DB)]
        Artifacts[Model Artifacts]
        EarthEngine[Google Earth Engine Datasets]
    end

    Frontend --> API
    API --> Services
    GEEService --> EarthEngine
    ModelService --> Artifacts
    Inference --> ModelService
    DBService --> SQLite
    AnalyticsAPI --> DBService
    Prediction --> Inference
    Prediction --> DBService
```

## 8.3 Data Flow Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant B as FastAPI Backend
    participant G as Google Earth Engine
    participant M as ML Model
    participant D as SQLite DB

    U->>F: Select location on map
    F->>B: Send coordinates
    B->>G: Request environmental features
    G-->>B: Return geospatial data/features
    B->>M: Build feature vector and run prediction
    M-->>B: Prediction + confidence
    B->>D: Store prediction record
    B-->>F: Return result
    F-->>U: Display status, confidence, range, recommendations
```

---

# 9. Database Design

## 9.1 Database Choice

SQLite is used for the local demonstration because it is lightweight, portable, and requires no separate database server. The database is stored as a local file:

```text
data/aquapredict_local.db
```

This makes the system easy to demonstrate on a laptop. In production, the database layer can be migrated to Oracle, PostgreSQL, or another managed database without changing the high-level system architecture.

## 9.2 Main Tables

### raw_weather_data

Stores climate/weather records by location and date.

Key fields:

- id
- longitude
- latitude
- date_recorded
- temperature
- precipitation
- pressure
- humidity
- wind_speed
- data_source
- created_at

### ml_features

Stores engineered model features.

Key fields:

- id
- longitude
- latitude
- date_recorded
- month
- dayofyear
- lag1_precip
- lag2_precip
- roll3_precip
- roll7_precip
- air_temp_2m
- dewpoint_2m
- mslp
- surface_pressure
- u10
- v10

### predictions

Stores prediction outputs.

Key fields:

- id
- longitude
- latitude
- prediction_date
- model_name
- predicted_value
- confidence_score
- data_source
- created_at

### model_metadata

Stores model performance and registry information.

Key fields:

- id
- model_name
- model_version
- model_type
- accuracy_score
- mae
- rmse
- r2_score
- training_samples
- model_path
- is_active

### app_logs

Stores system events and audit records.

Key fields:

- id
- log_level
- service_name
- message
- error_details
- created_at

## 9.3 ER Diagram

```mermaid
erDiagram
    RAW_WEATHER_DATA {
        int id PK
        float longitude
        float latitude
        date date_recorded
        float temperature
        float precipitation
        float pressure
        float humidity
        string data_source
        datetime created_at
    }

    ML_FEATURES {
        int id PK
        float longitude
        float latitude
        date date_recorded
        int month
        int dayofyear
        float lag1_precip
        float lag2_precip
        float roll3_precip
        float roll7_precip
        float air_temp_2m
        float surface_pressure
    }

    MODEL_METADATA {
        int id PK
        string model_name
        string model_version
        string model_type
        float accuracy_score
        float mae
        float rmse
        float r2_score
        int training_samples
        string model_path
        bool is_active
    }

    PREDICTIONS {
        int id PK
        float longitude
        float latitude
        date prediction_date
        string model_name
        float predicted_value
        float confidence_score
        string data_source
        datetime created_at
    }

    APP_LOGS {
        int id PK
        string log_level
        string service_name
        string message
        string error_details
        datetime created_at
    }

    MODEL_METADATA ||--o{ PREDICTIONS : "model_name"
    RAW_WEATHER_DATA ||--o{ ML_FEATURES : "location/date"
```

---

# 10. Implementation

## 10.1 Frontend Implementation

The frontend is implemented using:

- Next.js 14.
- React.
- TypeScript.
- Tailwind CSS.
- Leaflet maps.
- Recharts.
- Zustand for state management.

Main pages include:

- Dashboard and map interface.
- Dataset preview.
- Analytics dashboard.
- Reports page.
- History page.
- Settings page.

## 10.2 Backend Implementation

The backend is implemented using FastAPI. It exposes endpoints for:

- Health checks.
- Aquifer prediction.
- Recharge forecasting.
- Precipitation inference.
- Data source listing.
- Dataset preview.
- Analytics summary.
- Model information.
- Export/report generation.
- Settings management.

Important endpoints include:

```text
GET  /health
POST /api/v1/predict/aquifer
POST /api/v1/predict/recharge
POST /api/inference/predict
GET  /api/v1/data/sources
GET  /api/v1/data/preview/{dataset_id}
GET  /api/v1/analytics/dashboard-summary
GET  /api/v1/models
POST /api/v1/export
```

## 10.3 Google Earth Engine Integration

The GEE service initializes Earth Engine using the configured project:

```text
GEE_PROJECT=aquapredict-493217
```

When authenticated, the backend can request GEE datasets such as:

- CHIRPS precipitation.
- ERA5 temperature.
- SRTM elevation.
- Sentinel-2 NDVI.
- ESA WorldCover.

If GEE is unavailable, the system can fall back to local or simulated features so the application remains usable for demonstration.

## 10.4 Machine Learning Model Implementation

The system uses a model-service approach. Model artifacts are stored locally and loaded by the backend.

Supported model concepts:

- XGBoost as the primary deployed model.
- Random Forest as a comparative non-linear model.
- Linear Regression as a baseline model.

The system is designed so that models can be compared, reloaded, and replaced without redesigning the frontend.

## 10.5 Prediction Output

For aquifer prediction, the system returns:

- Location.
- Prediction status: present or absent.
- Confidence probability.
- Confidence interval.
- Depth-band estimates.
- Geological interpretation.
- Recommended drilling-depth range.
- Features used.
- Data source.

Example:

```text
Location: 3.3569° N, 36.1243° E
Prediction: Present
Confidence: 74.8%
Range: 62.8% - 82.8%
Recommendation: Further investigation recommended
```

This means that the selected area has promising aquifer potential, but professional field validation is still required.

---

# 11. System Testing and Validation

## 11.1 Backend Health Test

The backend health endpoint confirms that the API is running and reports service status.

Test endpoint:

```text
GET http://localhost:8000/health
```

Expected result:

```text
status: healthy
gee: true
models: true
data_source: Local SQLite database
```

## 11.2 Google Earth Engine Test

GEE authentication is verified by initializing Earth Engine with the project and running a simple request:

```powershell
.\env\Scripts\python.exe -c "import ee; ee.Initialize(project='aquapredict-493217'); print(ee.Number(1).getInfo())"
```

Expected output:

```text
1
```

## 11.3 Database Test

The local database is initialized using:

```powershell
.\modules\backend\env\Scripts\python.exe scripts\init_local_db.py
```

Expected output:

```text
Local DB ready
Weather records: 900
Predictions: ...
Models: 3
```

## 11.4 Prediction Endpoint Test

Aquifer prediction can be tested by sending coordinates:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/v1/predict/aquifer `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"location":{"lat":-1.2921,"lon":36.8219},"use_real_data":true}'
```

## 11.5 Frontend Test

Frontend testing includes:

- Opening the dashboard.
- Selecting a map location.
- Running prediction.
- Navigating datasets, analytics, reports, history, and settings.
- Confirming prediction records appear in analytics/database outputs.

## 11.6 Model Validation Approach

Prediction quality should be evaluated using known ground-truth data such as borehole records, historical precipitation records, hydrological observations, or validated aquifer maps.

Relevant metrics include:

- MAE for precipitation/regression error.
- RMSE for larger-error sensitivity.
- R² for explained variance.
- Accuracy, precision, recall, and ROC-AUC for classification tasks.

---

# 12. System Demonstration Guide

## 12.1 Demo Preparation

Start the backend:

```powershell
cd C:\Users\Administrator\Desktop\AquaPredict\AquaPredict\modules\backend
.\env\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Start the frontend:

```powershell
cd C:\Users\Administrator\Desktop\AquaPredict\AquaPredict\modules\frontend
npm.cmd run dev
```

Open:

```text
Frontend: http://localhost:3000
Backend Docs: http://localhost:8000/api/docs
Health: http://localhost:8000/health
```

## 12.2 Recommended Demo Order

1. Show backend terminal and confirm GEE initialization.
2. Show `/health` endpoint.
3. Open frontend dashboard.
4. Show map and select a location.
5. Press Predict Aquifer.
6. Explain status, confidence, and confidence range.
7. Open FastAPI Swagger docs.
8. Show GEE data preview page.
9. Show SQLite database records.
10. Show analytics dashboard.
11. Show reports page.
12. Show settings page.

## 12.3 Demo Script

> This is AquaPredict, a geospatial AI decision-support system for aquifer prediction. The system begins with a user selecting a location on the map. The frontend sends the coordinates to the FastAPI backend, which retrieves or derives environmental features such as rainfall, terrain, vegetation, temperature, and land cover. The machine learning model then produces an aquifer-potential result with confidence. The result is displayed to the user and also stored in the local SQLite database so that it can be used for analytics and reporting.

## 12.4 How to Explain a Prediction

If the result is:

```text
Status: Present
Confidence: 74.8%
Range: 62.8% - 82.8%
```

Explain:

> The system predicts that aquifer presence is likely at this location. A confidence of 74.8% indicates that the environmental conditions are fairly favorable. The confidence range shows uncertainty, so this should be interpreted as a screening result. Field validation is still necessary before drilling.

## 12.5 How to Explain the Database

> For local demonstration, SQLite is used as a real local database. It stores prediction records, model metadata, weather records, and logs. This allows the system to keep history, generate analytics, and support reporting without requiring a cloud database during presentation.

---

# 13. Challenges and Solutions

## 13.1 GEE Authentication

Challenge: Google Earth Engine requires authentication and a valid cloud project.  
Solution: Earth Engine authentication was configured, and the project ID was added to the environment configuration.

## 13.2 Local Database Replacement

Challenge: The original architecture referenced Oracle Cloud services, but the final demonstration needed to run locally.  
Solution: SQLite was implemented as a portable local persistence layer.

## 13.3 Dataset Availability

Challenge: Some satellite datasets may not have imagery for selected date ranges.  
Solution: The system provides warnings and continues running. Safe date ranges can be used during demonstration.

## 13.4 Model Management

Challenge: Multiple model artifacts require careful version and environment management.  
Solution: The system follows a model-service approach so models can be registered, compared, reloaded, and replaced.

## 13.5 System Integration

Challenge: The project combines frontend, backend, database, GEE, ML, and reporting.  
Solution: Modular design separates responsibilities across services and modules.

---

# 14. Limitations

AquaPredict has the following limitations:

- Predictions require field validation before practical drilling decisions.
- GEE access depends on internet connectivity and Google Earth Engine availability.
- Model performance depends on the quality and representativeness of training data.
- Local SQLite is suitable for demonstration, but large-scale production may require a stronger database system.
- Satellite data may contain temporal gaps, cloud effects, or spatial-resolution limitations.
- More borehole and hydrogeological ground-truth data is required for stronger validation.

---

# 15. Future Enhancements

Future work may include:

1. Integrating real borehole records for validation.
2. Improving model training with larger ground-truth datasets.
3. Adding ensemble model comparison.
4. Implementing user authentication and role-based access.
5. Adding downloadable PDF reports.
6. Deploying to cloud infrastructure.
7. Adding scheduled automatic GEE ingestion.
8. Adding explainable AI feature-importance visualizations.
9. Supporting mobile/offline field use.
10. Migrating from SQLite to PostgreSQL, Oracle, or another production database.

---

# 16. Conclusion

AquaPredict demonstrates how geospatial data, machine learning, database storage, and web technologies can be combined into a practical groundwater decision-support system. The project provides an interactive way to assess aquifer potential, preview environmental datasets, store prediction records, and visualize analytics and reports.

The system is not intended to replace hydrogeological fieldwork. Instead, it helps identify promising locations for further investigation, reducing uncertainty and supporting better water-resource planning.

As a final-year computing project, AquaPredict demonstrates full-stack development, API design, geospatial data integration, machine learning inference, database design, analytics, and report-oriented decision support.

---

# 17. References

The following references are recommended for the final report. Replace or expand them according to the exact referencing style required by the institution.

1. Gorelick, N. et al. Google Earth Engine: Planetary-scale geospatial analysis for everyone.
2. Funk, C. et al. The Climate Hazards Infrared Precipitation with Stations dataset.
3. Hersbach, H. et al. The ERA5 global reanalysis dataset.
4. Farr, T. G. et al. The Shuttle Radar Topography Mission.
5. Chen, T. and Guestrin, C. XGBoost: A scalable tree boosting system.
6. Breiman, L. Random Forests.
7. Relevant groundwater-potential mapping and remote-sensing journal articles.
8. Google Earth Engine official documentation.
9. FastAPI official documentation.
10. SQLite official documentation.

---

# 18. Appendices

## Appendix A: Key Environment Variables

```env
GEE_PROJECT=aquapredict-493217
AQUAPREDICT_OFFLINE=false
DATABASE_URL=sqlite:///./aquapredict_local.db
LOCAL_DATABASE_PATH=./data/aquapredict_local.db
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Appendix B: Key Commands

Authenticate Google Earth Engine:

```powershell
.\modules\backend\env\Scripts\earthengine.exe authenticate
```

Initialize local database:

```powershell
.\modules\backend\env\Scripts\python.exe scripts\init_local_db.py
```

Start backend:

```powershell
cd modules\backend
.\env\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Start frontend:

```powershell
cd modules\frontend
npm.cmd run dev
```

## Appendix C: Sample API Calls

Health check:

```powershell
Invoke-RestMethod http://localhost:8000/health
```

Aquifer prediction:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/v1/predict/aquifer `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"location":{"lat":-1.2921,"lon":36.8219},"use_real_data":true}'
```

Precipitation inference:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/inference/predict `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"lat":-1.2921,"lon":36.8219,"date":"2026-05-03","model_name":"xgboost"}'
```

## Appendix D: Likely Examiner Questions and Answers

### Why SQLite instead of Oracle?

SQLite is used for the local final demonstration because it is portable, lightweight, and does not require a server or cloud subscription. The system architecture can later be migrated to Oracle, PostgreSQL, or another production database.

### Why XGBoost?

XGBoost is suitable for structured environmental and geospatial features because it handles non-linear relationships, feature interactions, and tabular data effectively. Random Forest and Linear Regression can also be used for comparison and benchmarking.

### How does the system decide present or absent?

The model calculates an aquifer-potential probability. If the probability is above the decision threshold, the system displays present. If it is below the threshold, it displays absent.

### How reliable are the predictions?

The system provides confidence and uncertainty ranges, but final reliability depends on validation with real ground-truth data such as borehole records and hydrogeological surveys. AquaPredict is a decision-support tool, not a replacement for field validation.

### What is innovative about the project?

The project integrates Google Earth Engine, machine learning, an interactive map interface, backend APIs, local database storage, analytics, and reporting into one end-to-end groundwater decision-support workflow.

