# E-commerce Reporting System – Design Document

## 1. Project Overview

This project is a high-volume E-commerce Reporting System for a D2C Ethnic Wear Brand.

The system separates the operational database from the reporting database to improve reporting performance and reduce the load on transactional operations.

## 2. Technology Stack

- Programming Language: Python
- Backend Framework: FastAPI
- Database: MySQL 8.0
- ORM: SQLAlchemy
- ETL: Python
- Scheduler: APScheduler
- API Documentation: Swagger / OpenAPI
- Testing: Pytest and Python Performance Testing

## 3. System Architecture

The system contains two databases:

### Source Database
Stores operational data:
- Customers
- Products
- Orders
- Order Items
- Payments

### Reporting Database
Stores analytical data:
- Sales Reports
- Customer Reports
- Product Reports
- Audit Logs

## 4. ETL Process

The ETL process performs:

1. Extract data from the Source Database.
2. Transform data into reporting summaries.
3. Load transformed data into the Reporting Database.
4. Create audit log entries.
5. Run automatically every 5 minutes using APScheduler.

## 5. Reporting APIs

The FastAPI application provides:

- GET /reports/sales
- GET /reports/customers
- GET /reports/products
- GET /reports/audit
- GET /consistency
- GET /health

## 6. Data Consistency

The consistency module compares source and reporting record counts for customers and products.

Current sample test:
- Source Customers: 5
- Reporting Customers: 5
- Source Products: 5
- Reporting Products: 5

Result: PASSED.

## 7. Audit Logging

Every ETL refresh creates audit records for:
- Sales Reports
- Customer Reports
- Product Reports

## 8. Performance Testing

A local performance test was conducted using 50 sequential API requests.

Results:
- Successful Requests: 50
- Average Response Time: 6.57 ms
- Minimum Response Time: 3.96 ms
- Maximum Response Time: 90.26 ms

These are local test results and do not represent production capacity.

## 9. Future Improvements

- Incremental ETL processing
- Authentication and role-based access
- More detailed consistency validation