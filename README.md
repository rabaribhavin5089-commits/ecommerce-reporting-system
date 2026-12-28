# E-commerce Reporting System

## Project Overview
A high-volume E-commerce Reporting System designed for a D2C Ethnic Wear Brand.

## Technology Stack
- Python
- FastAPI
- MySQL 8.0
- SQLAlchemy
- APScheduler
- Swagger / OpenAPI

## Features
- Separate source and reporting databases
- ETL data processing
- Sales, customer and product reports
- Audit logging
- Data consistency checking
- Automated ETL scheduling
- REST API documentation
- Performance testing

## API Endpoints
- GET /reports/sales
- GET /reports/customers
- GET /reports/products
- GET /reports/audit
- GET /consistency
- GET /health

## Performance Testing
- Total requests: 50
- Successful requests: 50
- Average response time: 6.57 ms

*Results are from a local sequential test.*

## Documentation
- docs/DESIGN.md
- docs/CAPACITY_ESTIMATE.md

## Run Locally
Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger:

http://127.0.0.1:8000/docs
