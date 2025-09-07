# SDS Chemical Inventory & Reporting System

## Overview
The SDS Chemical Inventory & Reporting System is a FastAPI application designed to manage chemical inventories and track safety data sheets (SDS). It provides a RESTful API for creating, reading, updating, and deleting chemical records and their associated inventory logs.

## Project Structure
```
sds_chemical_inventory/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── schemas.py
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── chemical.py
│   │   └── inventory_log.py
│   └── api/
│       ├── __init__.py
│       ├── chemicals.py
│       └── inventory_logs.py
├── alembic/
│   ├── versions/
│   ├── env.py
│   ├── script.py.mako
│   └── README
├── scripts/
│   └── entrypoint.sh
├── docker-compose.yml
├── Dockerfile
├── alembic.ini
├── requirements.txt
├── .env
├── run.sh
└── README.md
```

## Setup Instructions

1. **Copy the environment variables:**
    - In the root folder create a .env file and paste the following content.
    ### Database Configuration
      POSTGRES_HOST=db <br>
      POSTGRES_PORT=5432 <br>
      POSTGRES_DB=sds_inventory <br>
      POSTGRES_USER=postgres <br>
      POSTGRES_PASSWORD=testpassword123

      ### Application Settings
      ENVIRONMENT=local

2. **Run the application:**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

3. **Access the API:**
   - The API will be available at `http://localhost:8000`.
   - Visit `http://localhost:8000/docs` for interactive API documentation.

