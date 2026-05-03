"""
Local data service for AquaPredict.

The module name is kept for compatibility with existing routers, but the
default backend is SQLite so the project can run fully on a laptop. Oracle can
still be added later behind the same API if needed.
"""

import logging
import math
import os
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class OracleDataService:
    """SQLite-backed data service with the same public methods as the old Oracle service."""

    def __init__(self):
        root = Path(__file__).resolve().parents[4]
        db_path = os.getenv("LOCAL_DATABASE_PATH", str(root / "data" / "aquapredict_local.db"))
        self.db_path = Path(db_path)
        if not self.db_path.is_absolute():
            self.db_path = root / self.db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self._initialize()

    def _initialize(self):
        cursor = self.connection.cursor()
        cursor.executescript(
            """
            CREATE TABLE IF NOT EXISTS raw_weather_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                longitude REAL NOT NULL,
                latitude REAL NOT NULL,
                date_recorded TEXT NOT NULL,
                temperature REAL,
                precipitation REAL,
                pressure REAL,
                humidity REAL,
                wind_speed REAL,
                wind_direction REAL,
                data_source TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (longitude, latitude, date_recorded)
            );

            CREATE TABLE IF NOT EXISTS ml_features (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                longitude REAL NOT NULL,
                latitude REAL NOT NULL,
                date_recorded TEXT NOT NULL,
                month INTEGER,
                dayofyear INTEGER,
                sin_day REAL,
                cos_day REAL,
                lag1_precip REAL,
                lag2_precip REAL,
                roll3_precip REAL,
                roll7_precip REAL,
                air_temp_2m REAL,
                dewpoint_2m REAL,
                mslp REAL,
                surface_pressure REAL,
                u10 REAL,
                v10 REAL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (longitude, latitude, date_recorded)
            );

            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                longitude REAL NOT NULL,
                latitude REAL NOT NULL,
                prediction_date TEXT NOT NULL,
                model_name TEXT NOT NULL,
                predicted_value REAL,
                confidence_score REAL,
                data_source TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS app_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                log_level TEXT,
                service_name TEXT,
                message TEXT,
                error_details TEXT,
                user_id TEXT,
                request_id TEXT,
                ip_address TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS model_metadata (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                model_name TEXT NOT NULL,
                model_version TEXT,
                model_type TEXT,
                training_date TEXT,
                accuracy_score REAL,
                mae REAL,
                rmse REAL,
                r2_score REAL,
                feature_count INTEGER,
                training_samples INTEGER,
                model_path TEXT,
                is_active INTEGER DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (model_name, model_version)
            );
            """
        )
        self.connection.commit()
        self._seed_if_empty()

    def _seed_if_empty(self):
        cursor = self.connection.cursor()
        weather_count = cursor.execute("SELECT COUNT(*) FROM raw_weather_data").fetchone()[0]
        if weather_count:
            return

        logger.info("Seeding local SQLite database with demo weather/model data")
        locations = [
            ("Nairobi", 36.8219, -1.2921, 22.0, 2.8),
            ("Mombasa", 39.6682, -4.0435, 28.0, 4.0),
            ("Kisumu", 34.7617, -0.0917, 24.5, 5.5),
            ("Nyeri", 36.9476, -0.4170, 19.5, 3.8),
            ("Eldoret", 35.2698, 0.5143, 18.7, 4.6),
        ]
        today = datetime.utcnow().date()
        for day_offset in range(180):
            date_value = today - timedelta(days=day_offset)
            seasonal = 1.0 + 0.7 * math.sin((date_value.timetuple().tm_yday / 365.25) * 2 * math.pi)
            for idx, (_, lon, lat, temp_base, rain_base) in enumerate(locations):
                rainfall = max(0.0, rain_base * seasonal + ((day_offset + idx * 3) % 7) * 0.35)
                temperature = temp_base + math.sin(day_offset / 14) * 1.8
                pressure = 1012.0 - abs(lat) * 1.5
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO raw_weather_data
                    (longitude, latitude, date_recorded, temperature, precipitation, pressure,
                     humidity, wind_speed, wind_direction, data_source)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        lon,
                        lat,
                        date_value.isoformat(),
                        round(temperature, 2),
                        round(rainfall, 2),
                        round(pressure, 2),
                        round(62 + rainfall * 2, 2),
                        round(2.5 + (idx * 0.4), 2),
                        120 + idx * 20,
                        "GEE/local seed",
                    ),
                )

        models = [
            ("Random Forest", "1.0", "regression", 0.9156, 0.5891, 0.8567, 0.9087, 10000),
            ("Linear Regression", "1.0", "regression", 0.8523, 0.7234, 1.0234, 0.8456, 10000),
            ("XGBoost", "1.0", "regression", 0.9245, 0.5234, 0.8123, 0.9201, 10000),
        ]
        for name, version, model_type, accuracy, mae, rmse, r2, samples in models:
            cursor.execute(
                """
                INSERT OR IGNORE INTO model_metadata
                (model_name, model_version, model_type, training_date, accuracy_score, mae, rmse,
                 r2_score, feature_count, training_samples, model_path, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
                """,
                (
                    name,
                    version,
                    model_type,
                    today.isoformat(),
                    accuracy,
                    mae,
                    rmse,
                    r2,
                    16,
                    samples,
                    f"model_artifacts/{name.replace(' ', '_')}.joblib",
                ),
            )

        for i in range(120):
            loc = locations[i % len(locations)]
            model = models[i % len(models)][0]
            date_value = today - timedelta(days=i % 60)
            cursor.execute(
                """
                INSERT INTO predictions
                (longitude, latitude, prediction_date, model_name, predicted_value, confidence_score, data_source)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    loc[1],
                    loc[2],
                    date_value.isoformat(),
                    model,
                    round(0.5 + (i % 20) * 0.18, 4),
                    round(0.76 + (i % 18) * 0.01, 4),
                    "local",
                ),
            )
        self.connection.commit()

    def is_available(self) -> bool:
        return self.connection is not None

    def get_latest_precipitation(self, days: int = 7) -> Dict:
        cursor = self.connection.cursor()
        rows = cursor.execute(
            """
            SELECT precipitation, date_recorded
            FROM raw_weather_data
            ORDER BY date_recorded DESC
            LIMIT ?
            """,
            (days,),
        ).fetchall()
        values = [float(row["precipitation"] or 0) for row in rows]
        if not values:
            return {}
        return {
            "avg_precip": sum(values) / len(values),
            "max_precip": max(values),
            "min_precip": min(values),
            "total_precip": sum(values),
            "days_count": len(values),
            "period_days": days,
            "start_date": rows[-1]["date_recorded"],
            "end_date": rows[0]["date_recorded"],
            "data_source": "Local SQLite + GEE-ready pipeline",
        }

    def get_monthly_summary(self, year: Optional[int] = None) -> List[Dict]:
        query = """
            SELECT substr(date_recorded, 1, 7) AS year_month,
                   substr(date_recorded, 1, 4) AS year,
                   substr(date_recorded, 6, 2) AS month,
                   COUNT(*) AS days_count,
                   AVG(precipitation) AS avg_precip,
                   MAX(precipitation) AS max_precip,
                   SUM(precipitation) AS total_precip
            FROM raw_weather_data
        """
        params = []
        if year:
            query += " WHERE substr(date_recorded, 1, 4) = ?"
            params.append(str(year))
        query += " GROUP BY year_month, year, month ORDER BY year_month"
        rows = self.connection.execute(query, params).fetchall()
        return [
            {
                "year_month": row["year_month"],
                "year": int(row["year"]),
                "month": int(row["month"]),
                "days_count": int(row["days_count"]),
                "avg_precip": float(row["avg_precip"] or 0),
                "max_precip": float(row["max_precip"] or 0),
                "total_precip": float(row["total_precip"] or 0),
            }
            for row in rows
        ]

    def get_prediction_stats(self) -> Dict:
        cursor = self.connection.cursor()
        total = cursor.execute("SELECT COUNT(*) FROM predictions").fetchone()[0]
        by_model_rows = cursor.execute("SELECT model_name, COUNT(*) FROM predictions GROUP BY model_name").fetchall()
        avg_confidence = cursor.execute("SELECT AVG(confidence_score) FROM predictions").fetchone()[0] or 0
        return {
            "status": "success",
            "total": int(total),
            "by_model": {row[0]: int(row[1]) for row in by_model_rows},
            "avg_confidence": float(avg_confidence),
            "data_source": "Local SQLite",
        }

    def get_weather_stats(self) -> Dict:
        cursor = self.connection.cursor()
        total = cursor.execute("SELECT COUNT(*) FROM raw_weather_data").fetchone()[0]
        unique_locations = cursor.execute(
            "SELECT COUNT(*) FROM (SELECT DISTINCT longitude, latitude FROM raw_weather_data)"
        ).fetchone()[0]
        row = cursor.execute("SELECT MIN(date_recorded), MAX(date_recorded) FROM raw_weather_data").fetchone()
        return {
            "status": "success",
            "total_records": int(total),
            "date_range": {"start": row[0], "end": row[1]},
            "unique_locations": int(unique_locations),
            "data_source": "Local SQLite",
        }

    def get_model_stats(self) -> Dict:
        rows = self.connection.execute(
            """
            SELECT model_name, model_version, accuracy_score, mae, rmse, r2_score, training_samples, is_active
            FROM model_metadata
            ORDER BY accuracy_score DESC
            """
        ).fetchall()
        return {
            "status": "success",
            "models": [
                {
                    "name": row["model_name"],
                    "version": row["model_version"],
                    "accuracy": float(row["accuracy_score"] or 0),
                    "mae": float(row["mae"] or 0),
                    "rmse": float(row["rmse"] or 0),
                    "r2_score": float(row["r2_score"] or 0),
                    "training_samples": int(row["training_samples"] or 0),
                    "is_active": bool(row["is_active"]),
                }
                for row in rows
            ],
            "count": len(rows),
            "data_source": "Local SQLite",
        }

    def get_dashboard_summary(self) -> Dict:
        cursor = self.connection.cursor()
        weather_count = cursor.execute("SELECT COUNT(*) FROM raw_weather_data").fetchone()[0]
        predictions_count = cursor.execute("SELECT COUNT(*) FROM predictions").fetchone()[0]
        models_count = cursor.execute("SELECT COUNT(*) FROM model_metadata WHERE is_active = 1").fetchone()[0]
        avg_confidence = cursor.execute("SELECT AVG(confidence_score) FROM predictions").fetchone()[0] or 0
        monthly_data = self.get_monthly_summary()[-12:]
        by_model_rows = cursor.execute(
            "SELECT model_name, COUNT(*) AS count, AVG(confidence_score) AS avg_confidence FROM predictions GROUP BY model_name"
        ).fetchall()
        locations_rows = cursor.execute(
            """
            SELECT ROUND(longitude, 2) AS lon, ROUND(latitude, 2) AS lat, COUNT(*) AS obs_count
            FROM raw_weather_data
            GROUP BY ROUND(longitude, 2), ROUND(latitude, 2)
            ORDER BY obs_count DESC
            """
        ).fetchall()
        names = ["Nairobi", "Mombasa", "Kisumu", "Nyeri", "Eldoret"]
        return {
            "status": "success",
            "data_source": "Local SQLite",
            "summary": {
                "chirps_records": weather_count,
                "weather_observations": weather_count,
                "predictions": predictions_count,
                "active_models": models_count,
                "avg_confidence": float(avg_confidence),
            },
            "monthly_precipitation": monthly_data,
            "predictions_by_model": {
                row["model_name"]: {
                    "count": int(row["count"]),
                    "avg_confidence": float(row["avg_confidence"] or 0),
                }
                for row in by_model_rows
            },
            "models": self.get_model_stats()["models"],
            "locations": [
                {
                    "name": names[idx] if idx < len(names) else f"Location {idx + 1}",
                    "lon": float(row["lon"]),
                    "lat": float(row["lat"]),
                    "count": int(row["obs_count"]),
                }
                for idx, row in enumerate(locations_rows)
            ],
        }

    def store_prediction(
        self,
        lon: float,
        lat: float,
        prediction_date: str,
        model_name: str,
        predicted_value: float,
        confidence_score: float,
        data_source: str = "api",
    ):
        self.connection.execute(
            """
            INSERT INTO predictions
            (longitude, latitude, prediction_date, model_name, predicted_value, confidence_score, data_source)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (lon, lat, prediction_date, model_name, predicted_value, confidence_score, data_source),
        )
        self.connection.commit()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None


_oracle_service: Optional[OracleDataService] = None


def get_oracle_data_service() -> OracleDataService:
    global _oracle_service
    if _oracle_service is None:
        _oracle_service = OracleDataService()
    return _oracle_service
