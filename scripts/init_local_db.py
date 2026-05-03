"""Initialize the local AquaPredict SQLite database."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "modules" / "backend"
sys.path.insert(0, str(BACKEND))

from app.services.oracle_data_service import get_oracle_data_service


def main():
    service = get_oracle_data_service()
    summary = service.get_dashboard_summary()
    print(f"Local DB ready: {service.db_path}")
    print(f"Weather records: {summary['summary']['weather_observations']}")
    print(f"Predictions: {summary['summary']['predictions']}")
    print(f"Models: {summary['summary']['active_models']}")


if __name__ == "__main__":
    main()
