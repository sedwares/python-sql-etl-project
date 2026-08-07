# Python Batch ETL Pipeline

Production-style batch data engineering pipeline built with **Python, Pandas, PostgreSQL, Docker, SQL, and automated testing**.

This project demonstrates a complete end-to-end ETL workflow:

```
Raw CSV Data
      ↓
Data Extraction
      ↓
Data Validation & Transformation
      ↓
PostgreSQL Warehouse
      ↓
SQL Analytics
```

The goal of this project is to demonstrate production-oriented data engineering practices including modular architecture, data quality validation, database integration, logging, configuration management, and automated testing.

---

# Project Overview

This project implements a modular batch ETL pipeline that extracts sales data from CSV files, validates and transforms the data using Python and Pandas, loads the processed data into PostgreSQL, and provides SQL analytics queries for business reporting.

The pipeline was designed using production-style engineering principles:

- Modular ETL architecture
- Environment-based configuration
- Structured application logging
- Data quality validation
- PostgreSQL database integration
- Dockerized local development environment
- Automated testing with pytest

---

# Architecture

```text
                    CSV Source
                        |
                        v

                 Extract Layer
                 extract.py

                        |
                        v

           Transform + Data Validation
              transform.py

                        |
                        v

                  Load Layer
                   load.py

                        |
                        v

              PostgreSQL Database
                fact_sales table

                        |
                        v

             SQL Analytics Queries
```

---

# Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas |
| Database | PostgreSQL |
| Containerization | Docker Compose |
| Database Connectivity | SQLAlchemy + psycopg2 |
| Testing Framework | pytest |
| Configuration Management | python-dotenv |
| Query Language | SQL |
| Version Control | Git |

---

# Project Structure

```text
python-batch-etl-pipeline/

├── data/
│   ├── raw/
│   │   └── sales_raw.csv
│   └── processed/

├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── database.py
│   ├── config.py
│   ├── logging_config.py
│   └── main.py

├── sql/
│   ├── init.sql
│   └── analytics_queries.sql

├── tests/
│   ├── test_extract.py
│   ├── test_transform.py
│   └── test_load.py

├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

# Pipeline Workflow

## 1. Extract

The extraction layer:

- Reads raw CSV files using Pandas
- Validates source file availability
- Loads data into a DataFrame
- Logs extracted record counts

Implementation:

```
src/extract.py
```

---

## 2. Transform

The transformation layer performs:

- Required column validation
- Data type conversion
- Duplicate detection
- Null value checks
- Business rule validation
- Product cleanup
- Revenue calculation

Example:

```
total_amount = quantity × unit_price
```

Implementation:

```
src/transform.py
```

---

## 3. Load

The loading layer:

- Connects to PostgreSQL using SQLAlchemy
- Validates target schema requirements
- Loads processed data into PostgreSQL
- Tracks ingestion timestamp

Implementation:

```
src/load.py
```

---

## 4. Analytics

SQL queries are used to generate business metrics:

- Total revenue
- Revenue by product
- Daily sales trends
- Average order value
- Product performance

Implementation:

```
sql/analytics_queries.sql
```

---

# Database Schema

The pipeline loads data into the `fact_sales` table.

| Column | Type | Description |
|---|---|---|
| order_id | INTEGER | Unique order identifier |
| order_date | DATE | Date of transaction |
| product | VARCHAR | Product name |
| quantity | INTEGER | Number of units sold |
| unit_price | NUMERIC | Price per unit |
| total_amount | NUMERIC | Calculated sales amount |
| loaded_at | TIMESTAMP | Data ingestion timestamp |

Database initialization:

```
sql/init.sql
```

---

# Data Quality Validation

The pipeline includes multiple validation layers.

## Application-Level Validation

Implemented in Python:

- Required column validation
- Missing value checks
- Duplicate order detection
- Quantity validation
- Price validation
- Empty product validation

## Database-Level Validation

Implemented in PostgreSQL:

- Primary key constraints
- NOT NULL constraints
- CHECK constraints
- Timestamp defaults

This provides protection before data reaches analytics users.

---

# Running Locally

## Prerequisites

Required:

- Python 3.12+
- Docker Desktop
- Git

---

# Setup Environment

Clone repository:

```bash
git clone <repository-url>

cd python-batch-etl-pipeline
```

Create environment file:

```bash
cp .env.example .env
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Start PostgreSQL

Start the database container:

```bash
docker compose up -d
```

Verify:

```bash
docker compose ps
```

The PostgreSQL container should show:

```
healthy
```

---

# Run the ETL Pipeline

Execute the complete pipeline:

```bash
python -m src.main
```

Example output:

```
INFO etl_pipeline Starting batch ETL pipeline
INFO etl_pipeline Extracted 5 rows
INFO etl_pipeline Transformed 5 records
INFO etl_pipeline Loaded 5 records into fact_sales
INFO etl_pipeline Batch ETL pipeline completed successfully
```

---

# Run Tests

Execute automated tests:

```bash
pytest
```

Current test coverage includes:

- Extraction validation
- Transformation rules
- Data quality checks
- Database loading behavior

Example:

```
10 passed
```

---

# Example Analytics Queries

## Revenue by Product

```sql
SELECT
    product,
    SUM(quantity) AS units_sold,
    SUM(total_amount) AS revenue
FROM fact_sales
GROUP BY product
ORDER BY revenue DESC;
```

Example output:

```
Widget A | 7 | 70.00
Widget B | 3 | 46.50
Widget C | 3 | 21.00
```

---

# Design Decisions

## Why PostgreSQL?

PostgreSQL was selected instead of SQLite because it better represents production relational database environments.

Benefits:

- Strong schema enforcement
- SQL compatibility
- Realistic warehouse workflow

---

## Why Docker Compose?

Docker provides a consistent local development environment.

Instead of manually installing PostgreSQL:

```
docker compose up
```

creates the required database environment.

---

## Why Modular ETL Architecture?

Separating extraction, transformation, and loading allows:

- Easier testing
- Better maintainability
- Clear ownership of responsibilities
- Easier future scaling

---

## Why Automated Tests?

Data pipelines are production software.

Testing prevents:

- Broken transformations
- Invalid data loading
- Unexpected schema changes

---

# Future Improvements

Possible future enhancements:

- Add Apache Airflow orchestration
- Add dbt transformation models
- Add CI/CD pipeline with GitHub Actions
- Add data quality framework such as Great Expectations
- Add incremental loading strategy
- Add cloud deployment using AWS services
- Add monitoring and alerting

---

# Author

Built as a Data Engineering portfolio project demonstrating batch processing, SQL analytics, database engineering, and production-style software practices.