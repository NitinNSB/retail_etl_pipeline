# Simple ETL Project

This project demonstrates a basic ETL (Extract, Transform, Load) pipeline:

1. **Extract**: Load data from a CSV file into a Pandas DataFrame.
2. **Transform**: Apply necessary data transformations using Pandas.
3. **Load**: Insert the transformed data into a PostgreSQL database.

## Requirements

- Python 3.x
- pandas
- psycopg2 or SQLAlchemy

## Usage

1. Clone the repository.
2. Install dependencies:
3. Run the .py scripts in sql folder, to make database and tables.
4. Now run pipeline.py

## Project Structure

```
etl_project/
├── data\raw
├── pipeline
└── sql
|     |--database.py
|     |--schema.py
|-readme.md
|-requirements.txt
```