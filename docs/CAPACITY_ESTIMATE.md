# Capacity Estimate – E-commerce Reporting System

## 1. Project Overview

The system is designed to separate transactional workloads from analytical reporting workloads.

## 2. Current Test Environment

- Backend: Python FastAPI
- Database: MySQL 8.0
- ORM: SQLAlchemy
- Scheduler: APScheduler
- Test Records: 5 Customers, 5 Products, 5 Orders, 5 Order Items and 5 Payments.

## 3. Performance Test Results

A local test was conducted using 50 sequential API requests.

| Metric | Result |
|---|---:|
| Total Requests | 50 |
| Successful Requests | 50 |
| Average Response Time | 6.57 ms |
| Minimum Response Time | 3.96 ms |
| Maximum Response Time | 90.26 ms |

## 4. Capacity Planning Assumptions

For future planning, the following assumptions are used:

- Initial production dataset: 100,000 orders.
- Expected growth: 10 times the initial dataset.
- Planned dataset: 1,000,000 orders.
- Reporting database stores summarized reporting data.
- Source and reporting databases are hosted separately.

These are planning assumptions, not measured production capacity.

## 5. Scaling Strategy

- Add indexes to frequently filtered columns.
- Use incremental ETL instead of full refresh.
- Schedule ETL jobs according to workload.
- Use database connection pooling.
- Monitor query execution time.
- Scale database resources when required.

## 6. Conclusion

The current prototype successfully demonstrates reporting API functionality and basic local performance testing. Production capacity requires testing with larger datasets and realistic concurrent workloads.