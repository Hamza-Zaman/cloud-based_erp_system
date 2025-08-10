# Cloud-based ERP System Demo

## Overview
This is a simplified demo of a cloud-based ERP system, showing:
- Data ingestion from CSV
- Loading to cloud-hosted database (SQLite used as cloud simulation)
- Simple integration and querying

## Steps to Run
1. Run `etl/load_to_cloud.py` to load data into ERP database.
2. Run `integration/query_erp.py` to retrieve customer order values.

## Future Work
- Migrate database to Azure SQL
- Add authentication and API endpoints
- Integrate AI forecasting and anomaly detection
