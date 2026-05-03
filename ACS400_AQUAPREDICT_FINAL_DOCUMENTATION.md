# SCHOOL OF SCIENCE, ENGINEERING AND HEALTH

## DEPARTMENT OF COMPUTER SCIENCE

# AQUAPREDICT: GEOSPATIAL AI FOR AQUIFER PREDICTION AND GROUNDWATER DECISION SUPPORT

**Submitted by:**  
[Your Name]  
[Your Admission/Registration Number]

**In Partial Fulfilment for the Award of the Degree in**  
**[Your Programme Name]**

**Unit:** ACS 400 Final Project

**Campus:** [Your Campus]

**Date:** April 2026

---

# ACKNOWLEDGEMENT

I thank God for the strength, knowledge, and guidance throughout the development of this final year project. I am grateful for the opportunity to apply the skills acquired during my studies to design and implement a practical system that addresses a real-world challenge in water-resource planning.

I sincerely appreciate my supervisor, [Supervisor Name], for guidance, feedback, and academic support during the project period. I also thank the Department of Computer Science for providing the foundation and learning environment that enabled me to complete this work.

I extend my appreciation to my classmates, friends, and family for their encouragement and support. Their input, motivation, and patience contributed significantly to the successful completion of this project.

---

# DECLARATION

I declare that this final year project, titled **AquaPredict: Geospatial AI for Aquifer Prediction and Groundwater Decision Support**, is my original work and has not been submitted elsewhere for academic award. All sources, tools, references, datasets, and technologies used have been acknowledged appropriately.

I further declare that the system was implemented, tested, and documented in accordance with academic and professional standards.

**Student Name:** _______________________________  
**Admission/Registration Number:** _______________________________  
**Signature:** _______________________________  
**Date:** _______________________________

This project has been submitted for examination with the approval of the university supervisor.

**Supervisor Name:** _______________________________  
**Signature:** _______________________________  
**Date:** _______________________________

---

# ABSTRACT

AquaPredict is a geospatial artificial intelligence decision-support system developed to assist in aquifer prediction and groundwater planning. The system focuses on Kenya as a pilot region and provides an interactive platform where users can select a location on a map, request aquifer analysis, view prediction confidence, preview environmental datasets, and access analytics and reports.

The system integrates Google Earth Engine for satellite and geospatial data access, FastAPI for backend services, Next.js and React for the frontend interface, machine learning model services for prediction, and SQLite for local database persistence. The environmental data sources include CHIRPS precipitation, ERA5 climate data, SRTM elevation, Sentinel-2 vegetation indices, and ESA WorldCover land-cover information.

For local demonstration, SQLite is used instead of a cloud database to allow the system to run fully on a laptop while still using Google Earth Engine for real geospatial data access. AquaPredict is designed as a decision-support tool and not as a replacement for professional hydrogeological field surveys. Its purpose is to help identify promising groundwater zones that can be prioritized for further investigation.

---

# TABLE OF CONTENTS

ACKNOWLEDGEMENT  
DECLARATION  
ABSTRACT  
ABBREVIATIONS  

CHAPTER ONE: INTRODUCTION  
1.1 Background of the Study  
1.2 Project Overview  
1.3 Problem Identified  
1.4 Scope of the Project  

CHAPTER TWO: PROBLEM STATEMENT  
2.1 Problem Description  
2.2 General Objective  
2.3 Specific Objectives  
2.4 Justification  

CHAPTER THREE: LITERATURE REVIEW  
3.1 Existing Systems and Approaches  
3.2 Remote Sensing in Groundwater Studies  
3.3 Machine Learning in Geospatial Prediction  
3.4 Uniqueness of AquaPredict  

CHAPTER FOUR: RESEARCH METHODOLOGY  
4.1 Introduction  
4.2 Research Questions  
4.3 Methodology Used  
4.4 Requirement Analysis  
4.5 Design  
4.6 Implementation  
4.7 Testing  
4.8 Deployment and Maintenance  

CHAPTER FIVE: SYSTEM ANALYSIS AND DESIGN  
5.1 How the System Works  
5.2 System Architecture  
5.3 Data Flow Diagram  
5.4 Context Diagram  
5.5 Entity Relationship Diagram  
5.6 Database Design  

CHAPTER SIX: SYSTEM IMPLEMENTATION  
6.1 Frontend Implementation  
6.2 Backend Implementation  
6.3 Google Earth Engine Integration  
6.4 Machine Learning Model Service  
6.5 Local Database Implementation  
6.6 System Demonstration  

CHAPTER SEVEN: RECOMMENDATION AND CONCLUSION  
7.1 System Requirements  
7.2 Strengths  
7.3 Weaknesses  
7.4 Limitations  
7.5 Future Enhancements  
7.6 Conclusion  

REFERENCES  
APPENDICES  

---

# ABBREVIATIONS

**AI** - Artificial Intelligence  
**API** - Application Programming Interface  
**DB** - Database  
**DFD** - Data Flow Diagram  
**ERD** - Entity Relationship Diagram  
**GEE** - Google Earth Engine  
**GIS** - Geographic Information System  
**ML** - Machine Learning  
**NDVI** - Normalized Difference Vegetation Index  
**SRTM** - Shuttle Radar Topography Mission  
**TWI** - Topographic Wetness Index  
**UI** - User Interface  
**UX** - User Experience  

---

# CHAPTER ONE

# INTRODUCTION

## 1.1 Background of the Study

Water is one of the most important natural resources for human survival, agriculture, livestock, industry, and environmental sustainability. In Kenya and many other regions, water scarcity remains a major challenge due to uneven rainfall distribution, drought, population growth, and increasing demand for water.

Groundwater is an important alternative source of water because it is stored beneath the earth's surface in aquifers. However, identifying aquifer zones is not always simple. Traditional groundwater exploration usually requires field surveys, geological mapping, borehole drilling records, and geophysical investigations. These methods are valuable but can be expensive, time-consuming, and difficult to apply across large areas.

Modern geospatial technologies, remote sensing, and machine learning provide an opportunity to improve groundwater exploration. Satellite datasets can provide information about rainfall, elevation, slope, vegetation, land cover, and temperature. These variables can help estimate groundwater potential when combined with machine learning models.

## 1.2 Project Overview

AquaPredict is a geospatial AI decision-support system for aquifer prediction and groundwater planning. The system allows users to interact with a map, select a location, and request aquifer analysis. The backend retrieves or derives environmental features, runs prediction models, stores results in a database, and returns prediction output to the frontend.

The system includes:

- Interactive map interface.
- Google Earth Engine data access.
- Aquifer prediction.
- Recharge forecasting.
- Precipitation inference.
- Local database storage.
- Analytics dashboard.
- Reports page.
- Settings and model management.

## 1.3 Problem Identified

Groundwater planning is often limited by lack of accessible data-driven tools. Manual exploration can be expensive, and decision-makers may not have an integrated platform that combines satellite data, machine learning, maps, database storage, and reporting.

This creates a need for a system that can help identify promising groundwater zones before costly field validation is conducted.

## 1.4 Scope of the Project

The project covers:

- Development of a web-based geospatial prediction platform.
- Integration with Google Earth Engine.
- Local database storage using SQLite.
- Machine learning inference using model artifacts.
- Frontend dashboard, analytics, reports, datasets, history, and settings pages.
- Local laptop deployment for final project demonstration.

The project does not replace professional hydrogeological surveys. Instead, it supports preliminary decision-making.

---

# CHAPTER TWO

# PROBLEM STATEMENT

## 2.1 Problem Description

Many communities and institutions require reliable groundwater information, but aquifer identification is complex. Traditional surveys can be costly and require technical specialists. Without a digital decision-support tool, groundwater planning may rely on limited records, manual interpretation, and fragmented data sources.

The absence of a centralized system creates the following challenges:

1. **Limited preliminary screening:** It is difficult to quickly identify promising groundwater zones.
2. **High cost of field surveys:** Preliminary investigations may require significant resources.
3. **Fragmented environmental data:** Rainfall, elevation, vegetation, and land-cover information may exist separately.
4. **Limited visualization:** Decision-makers may lack interactive map-based tools.
5. **Poor data persistence:** Prediction outputs may not be stored for history, analytics, and reports.

## 2.2 General Objective

The general objective of the project is to design and implement a geospatial AI system for aquifer prediction and groundwater decision support using satellite data, machine learning, a web interface, and local database storage.

## 2.3 Specific Objectives

The specific objectives are:

1. To develop an interactive map-based frontend for selecting locations and viewing predictions.
2. To integrate Google Earth Engine datasets for geospatial and environmental data access.
3. To implement a FastAPI backend for prediction, analytics, dataset preview, reports, and settings.
4. To apply machine learning models for aquifer and precipitation-related prediction.
5. To store weather records, prediction outputs, model metadata, and logs in SQLite.
6. To provide analytics and report views for decision support.
7. To demonstrate the complete workflow from location selection to prediction, database capture, analytics, and reporting.

## 2.4 Justification

This project is justified because water-resource planning requires affordable and scalable decision-support tools. AquaPredict uses satellite data and machine learning to help identify promising areas for further groundwater investigation. It improves accessibility by providing a user-friendly web interface and supports accountability by storing results in a database.

The project also demonstrates originality, creativity, and innovation by combining:

- Google Earth Engine.
- Machine learning.
- Interactive mapping.
- Backend APIs.
- Local database persistence.
- Analytics and reports.

---

# CHAPTER THREE

# LITERATURE REVIEW

## 3.1 Existing Systems and Approaches

Groundwater exploration traditionally relies on hydrogeological surveys, geological maps, geophysical methods, and borehole records. These approaches are accurate when conducted properly, but they can be expensive and limited in spatial coverage.

Some digital GIS systems support groundwater mapping, but many are designed for experts and may not provide machine learning prediction, database capture, or integrated reporting in one platform.

## 3.2 Remote Sensing in Groundwater Studies

Remote sensing supports groundwater studies by providing environmental indicators over large areas. Useful variables include rainfall, elevation, slope, drainage patterns, vegetation, temperature, and land cover. These indicators can help estimate recharge potential and groundwater occurrence.

AquaPredict uses Google Earth Engine to access:

- CHIRPS precipitation.
- ERA5 climate data.
- SRTM elevation.
- Sentinel-2 NDVI.
- ESA WorldCover land cover.

## 3.3 Machine Learning in Geospatial Prediction

Machine learning models can learn relationships between environmental features and groundwater potential. XGBoost and Random Forest are useful for non-linear geospatial prediction, while Linear Regression can be used as an interpretable baseline model.

Machine learning is valuable because aquifer occurrence is influenced by multiple interacting factors, including climate, terrain, land cover, vegetation, and geology.

## 3.4 Uniqueness of AquaPredict

AquaPredict is unique because it combines:

- Satellite data access through GEE.
- Machine learning prediction.
- Interactive map-based user experience.
- FastAPI backend.
- Local database capture.
- Analytics and reports.
- A demonstration-ready local deployment.

The system is not only a prediction tool; it is an integrated decision-support workflow.

---

# CHAPTER FOUR

# RESEARCH METHODOLOGY

## 4.1 Introduction

The project follows a combined software development and data science methodology. The process involved analyzing requirements, identifying data sources, designing the system, implementing modules, testing functionality, and preparing the system for demonstration.

## 4.2 Research Questions

The project was guided by the following questions:

1. How can geospatial data be used to support groundwater prediction?
2. How can machine learning be integrated into a map-based decision-support system?
3. How can prediction outputs be stored and reused for analytics and reporting?
4. How can the system run locally while still accessing real geospatial data from GEE?

## 4.3 Methodology Used

The methodology involved:

1. Requirement analysis.
2. Data source identification.
3. System design.
4. Data ingestion.
5. Preprocessing.
6. Feature engineering.
7. Model inference.
8. Backend implementation.
9. Frontend implementation.
10. Database integration.
11. Testing and demonstration.

## 4.4 Requirement Analysis

Functional requirements included:

- Select location on map.
- Predict aquifer potential.
- Preview datasets.
- Store prediction records.
- Display analytics.
- Generate reports.
- Manage settings.

Non-functional requirements included:

- Usability.
- Portability.
- Scalability.
- Reliability.
- Clear system feedback.
- Maintainability.

## 4.5 Design

The system was designed using a layered architecture:

- Frontend layer.
- Backend API layer.
- Service layer.
- Data and model layer.

## 4.6 Implementation

Implementation was done using:

- Next.js and React for frontend.
- FastAPI for backend.
- SQLite for local database.
- Google Earth Engine for geospatial data.
- Local model artifacts for inference.

## 4.7 Testing

Testing included:

- Backend health checks.
- GEE authentication test.
- API endpoint tests.
- Prediction tests.
- Database insert/query tests.
- Frontend navigation tests.
- Dataset preview tests.

## 4.8 Deployment and Maintenance

For final presentation, the system runs locally on a laptop. Future deployment can be done on cloud infrastructure with a production database and automated data pipelines.

---

# CHAPTER FIVE

# SYSTEM ANALYSIS AND DESIGN

## 5.1 How the System Works

The user selects a location on the frontend map. The frontend sends the location coordinates to the FastAPI backend. The backend retrieves or derives environmental features from Google Earth Engine or local data. The model generates a prediction and confidence score. The result is returned to the frontend and stored in the SQLite database. Analytics and reports are generated from stored records.

## 5.2 System Architecture

```text
User Interface
  |
  v
Next.js Frontend
  - Dashboard
  - Map
  - Datasets
  - Analytics
  - Reports
  - Settings
  |
  v
FastAPI Backend
  - Prediction APIs
  - GEE data preview APIs
  - Analytics APIs
  - Export/report APIs
  |
  v
Service Layer
  - GEE Service
  - Model Service
  - Inference Pipeline
  - Local Database Service
  - Export Service
  |
  v
Data Layer
  - SQLite Database
  - Model Artifacts
  - Google Earth Engine Datasets
```

## 5.3 Data Flow Diagram

```text
DFD Level 0: AquaPredict Context

                  +-----------------------+
                  | Google Earth Engine   |
                  | CHIRPS, ERA5, SRTM,   |
                  | Sentinel-2, WorldCover|
                  +-----------+-----------+
                              |
                              | Environmental / satellite data
                              v
+----------------+     +------+-------+      +----------------------+
| User / Water   |---->| AquaPredict  |----->| Reports and Analytics|
| Planner        |     | System       |      | Output               |
+----------------+     +------+-------+      +----------------------+
      ^                       |
      |                       | Prediction records, model metadata,
      | Prediction results    | weather records, logs
      | and dashboards        v
      |                +------+-------+
      +----------------| SQLite DB    |
                       +--------------+
```

```text
DFD Level 1: Main System Processes

External Entity:
E1 User / Researcher / Water Planner
E2 Google Earth Engine

Data Stores:
D1 SQLite Database
D2 Model Artifacts

Processes:
P1 Select Location and Request Analysis
P2 Retrieve Environmental Data
P3 Build Feature Vector
P4 Run Machine Learning Prediction
P5 Store Prediction and Metadata
P6 Display Dashboard, Analytics, and Reports

Flow:

E1 User
   |
   | selected coordinates, prediction type, date range
   v
P1 Select Location and Request Analysis
   |
   | coordinates and request payload
   v
P2 Retrieve Environmental Data <---------- E2 Google Earth Engine
   |                                      CHIRPS, ERA5, SRTM,
   | environmental variables             Sentinel-2, WorldCover
   v
P3 Build Feature Vector
   |
   | model-ready features:
   | longitude, latitude, month, dayofyear,
   | precipitation, temperature, elevation,
   | slope, NDVI, land cover, lag features
   v
P4 Run Machine Learning Prediction <------ D2 Model Artifacts
   |
   | prediction result, confidence score,
   | confidence range, recommended output
   v
P5 Store Prediction and Metadata --------> D1 SQLite Database
   |
   | saved prediction history
   v
P6 Display Dashboard, Analytics, and Reports
   |
   | maps, charts, reports, history
   v
E1 User
```

```text
DFD Level 2: Aquifer Prediction Process

User selects point on map
        |
        v
Validate coordinates and request
        |
        v
Check real-data option
        |
        +-----------------------------+
        |                             |
        v                             v
Fetch GEE features              Use fallback/local features
        |                             |
        +-------------+---------------+
                      v
             Build aquifer feature set
                      |
                      v
          Run aquifer prediction logic
                      |
                      v
      Calculate confidence and range
                      |
                      v
       Generate depth-band recommendation
                      |
                      v
       Save result to predictions table
                      |
                      v
       Return result to frontend panel
```

## 5.4 Context Diagram

```text
                 +----------------------+
                 | Google Earth Engine  |
                 +----------+-----------+
                            |
                            | Satellite/geospatial data
                            v
+---------+        +--------+---------+        +------------------+
|  User   +------->+ AquaPredict      +------->+ Reports/Analytics |
+---------+        | System           |        +------------------+
                   +--------+---------+
                            |
             +--------------+--------------+
             |                             |
             v                             v
    +------------------+          +-------------------+
    | SQLite Database  |          | ML Model Artifacts |
    +------------------+          +-------------------+
```

## 5.5 Entity Relationship Diagram

```text
ERD: AquaPredict Local Database

+-------------------------+
| RAW_WEATHER_DATA        |
+-------------------------+
| PK id                   |
| longitude               |
| latitude                |
| date_recorded           |
| temperature             |
| precipitation           |
| pressure                |
| humidity                |
| wind_speed              |
| wind_direction          |
| data_source             |
| created_at              |
+-------------------------+
       |
       | same location/date used to derive
       | machine learning features
       v
+-------------------------+
| ML_FEATURES             |
+-------------------------+
| PK id                   |
| longitude               |
| latitude                |
| date_recorded           |
| month                   |
| dayofyear               |
| sin_day                 |
| cos_day                 |
| lag1_precip             |
| lag2_precip             |
| roll3_precip            |
| roll7_precip            |
| air_temp_2m             |
| dewpoint_2m             |
| mslp                    |
| surface_pressure        |
| u10                     |
| v10                     |
| created_at              |
+-------------------------+

+-------------------------+              +-------------------------+
| MODEL_METADATA          |              | PREDICTIONS             |
+-------------------------+              +-------------------------+
| PK id                   |              | PK id                   |
| model_name              |<-------------| FK model_name           |
| model_version           |  one model   | longitude               |
| model_type              |  can have    | latitude                |
| training_date           |  many        | prediction_date         |
| accuracy_score          |  predictions | predicted_value         |
| mae                     |              | confidence_score        |
| rmse                    |              | data_source             |
| r2_score                |              | created_at              |
| feature_count           |              +-------------------------+
| training_samples        |
| model_path              |
| is_active               |
| created_at              |
+-------------------------+

+-------------------------+
| APP_LOGS                |
+-------------------------+
| PK id                   |
| log_level               |
| service_name            |
| message                 |
| error_details           |
| user_id                 |
| request_id              |
| ip_address              |
| created_at              |
+-------------------------+
```

```text
ERD Relationship Explanation

1. RAW_WEATHER_DATA to ML_FEATURES
   Relationship: One-to-many or location/date-based association.
   Meaning: Weather observations for a location and date are used to generate
   engineered ML features such as lag precipitation and rolling precipitation.

2. MODEL_METADATA to PREDICTIONS
   Relationship: One-to-many.
   Meaning: One registered model can generate many prediction records.
   The predictions table stores model_name to identify which model produced
   each result.

3. APP_LOGS
   Relationship: Supports auditing and troubleshooting.
   Meaning: Logs are not directly dependent on one table. They record backend
   actions, errors, requests, and system events.
```

```text
Database Normalization Summary

The database separates:

1. Raw environmental records
   Stored in raw_weather_data.

2. Model-ready engineered variables
   Stored in ml_features.

3. Prediction outputs
   Stored in predictions.

4. Model registry/performance details
   Stored in model_metadata.

5. System monitoring and audit events
   Stored in app_logs.

This separation reduces duplication and allows prediction history, analytics,
and reporting to be generated from stored records.
```

## 5.6 Database Design

The local SQLite database file is:

```text
data/aquapredict_local.db
```

Main tables:

1. **raw_weather_data** - stores weather and climate records.
2. **ml_features** - stores machine learning features.
3. **predictions** - stores prediction outputs.
4. **model_metadata** - stores model details and metrics.
5. **app_logs** - stores system logs.

---

# CHAPTER SIX

# SYSTEM IMPLEMENTATION

## 6.1 Frontend Implementation

The frontend was implemented using Next.js, React, TypeScript, Tailwind CSS, Leaflet, and Recharts. It includes the following main views:

- Dashboard.
- Map interface.
- Prediction panel.
- Datasets page.
- Analytics dashboard.
- Reports page.
- History page.
- Settings page.

## 6.2 Backend Implementation

The backend was implemented using FastAPI. It provides REST APIs for:

- Health status.
- Aquifer prediction.
- Recharge forecasting.
- Precipitation inference.
- Dataset preview.
- Analytics.
- Settings.
- Export/report generation.
- Model listing and reload.

Important endpoints:

```text
GET  /health
POST /api/v1/predict/aquifer
POST /api/v1/predict/recharge
POST /api/inference/predict
GET  /api/v1/data/sources
GET  /api/v1/data/preview/{dataset_id}
GET  /api/v1/analytics/dashboard-summary
```

## 6.3 Google Earth Engine Integration

Google Earth Engine is used to access geospatial datasets. The project uses:

```env
GEE_PROJECT=aquapredict-493217
```

When the backend starts successfully, it logs:

```text
GEE initialized with default credentials
```

This confirms that the system can access Earth Engine.

## 6.4 Machine Learning Model Service

The system supports multiple model types:

- XGBoost as the primary deployed model.
- Random Forest as a comparison model.
- Linear Regression as a baseline model.

XGBoost is suitable because it performs well on structured tabular environmental features and can capture non-linear relationships.

## 6.5 Local Database Implementation

SQLite is used for local persistence. It stores:

- Weather records.
- Prediction records.
- Model metadata.
- System logs.

SQLite was selected for local demonstration because it is portable and does not require a server.

## 6.6 System Demonstration

The demonstration flow is:

1. Show backend running.
2. Show GEE initialized.
3. Open frontend dashboard.
4. Select a location on the map.
5. Predict aquifer potential.
6. Explain prediction status and confidence.
7. Show FastAPI Swagger documentation.
8. Show data preview from GEE.
9. Show SQLite database records.
10. Show analytics and reports.

## 6.7 Prediction Interpretation

If the system returns:

```text
Status: present
Confidence: 74.8%
Range: 62.8% - 82.8%
```

It means the selected location is predicted to have aquifer potential. The confidence indicates how strongly the model supports that prediction. The range shows uncertainty. Field validation is recommended before drilling.

---

# CHAPTER SEVEN

# RECOMMENDATION AND CONCLUSION

## 7.1 System Requirements

## Hardware Requirements

- Laptop or desktop computer.
- Minimum 8GB RAM.
- Stable internet connection for Google Earth Engine.
- Adequate storage for project files and database.

## Software Requirements

- Python 3.10 or higher.
- Node.js 18 or higher.
- FastAPI.
- Next.js.
- Google Earth Engine account.
- SQLite.
- Web browser.

## 7.2 Strengths

The strengths of AquaPredict include:

1. Integrates real geospatial data from Google Earth Engine.
2. Provides an interactive map-based interface.
3. Uses machine learning for prediction.
4. Stores prediction records in a local database.
5. Provides analytics and reporting views.
6. Runs locally for demonstration.
7. Has a modular architecture that can be extended.

## 7.3 Weaknesses

The weaknesses include:

1. Predictions require field validation.
2. GEE requires internet connectivity.
3. SQLite is not ideal for large-scale multi-user production.
4. Prediction accuracy depends on training and validation data quality.
5. Some satellite datasets may not be available for all date ranges.

## 7.4 Limitations

AquaPredict is a decision-support system, not a final drilling authority. It can identify promising groundwater zones but should be used with professional hydrogeological surveys and borehole validation.

## 7.5 Future Enhancements

Future enhancements include:

1. Integrating real borehole records.
2. Improving model validation.
3. Adding user authentication.
4. Adding role-based access control.
5. Adding PDF report downloads.
6. Deploying to cloud infrastructure.
7. Migrating database to PostgreSQL or Oracle for production.
8. Adding explainable AI feature-importance charts.
9. Adding mobile field support.
10. Automating scheduled GEE data ingestion.

## 7.6 Conclusion

AquaPredict demonstrates how geospatial data, machine learning, backend APIs, database storage, and modern web technologies can be integrated into a practical groundwater decision-support platform. The system allows users to select a location, run aquifer prediction, view confidence, store results, and analyze data through dashboards and reports.

The project addresses a real-world challenge in water-resource planning and demonstrates originality, creativity, and innovation through the integration of Google Earth Engine, machine learning, interactive mapping, local persistence, and reporting.

---

# REFERENCES

1. Google Earth Engine Documentation.  
2. FastAPI Documentation.  
3. SQLite Documentation.  
4. XGBoost Documentation.  
5. CHIRPS Precipitation Dataset Documentation.  
6. ERA5 Climate Reanalysis Documentation.  
7. SRTM Elevation Dataset Documentation.  
8. ESA WorldCover Dataset Documentation.  
9. Breiman, L. Random Forests.  
10. Chen, T. and Guestrin, C. XGBoost: A Scalable Tree Boosting System.  

---

# APPENDICES

## Appendix A: Environment Configuration

```env
GEE_PROJECT=aquapredict-493217
AQUAPREDICT_OFFLINE=false
DATABASE_URL=sqlite:///./aquapredict_local.db
LOCAL_DATABASE_PATH=./data/aquapredict_local.db
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Appendix B: Running the System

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

## Appendix C: Sample API Test

```powershell
Invoke-RestMethod http://localhost:8000/health
```

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/v1/predict/aquifer `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"location":{"lat":-1.2921,"lon":36.8219},"use_real_data":true}'
```

## Appendix D: Presentation Readiness

The system meets the final presentation expectation because it:

- Has a clear and original project scope.
- Runs locally.
- Demonstrates frontend and backend interaction.
- Uses Google Earth Engine.
- Stores captured information in a database.
- Provides prediction, analytics, and reports.
- Shows creativity and innovation in addressing groundwater decision support.
