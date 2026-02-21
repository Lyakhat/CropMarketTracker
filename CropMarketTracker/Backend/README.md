# KisanMandi Backend - FastAPI

A modular and simple FastAPI backend for the Crop Market Price Tracker. This backend integrates with MySQL to serve real-time crop prices, news, weather impact, and manage alerts.

## 📋 Prerequisites

- **Python 3.8+**
- **pip** (Python package manager)
- **MySQL Server** (Ensure it is running and you have a database created, e.g., `crop_tracker`)

## 🚀 Setup Instructions

1.  **Navigate to the backend directory**:
    ```bash
    cd backend
    ```

2.  **Create and Activate a Virtual Environment** (Recommended):
    ```bash
    # Create environment
    python -m venv venv

    # Activate environment (Windows)
    .\venv\Scripts\activate

    # Activate environment (Mac/Linux)
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    - Open the `.env` file in the `backend` directory.
    - Update `DATABASE_URL` with your MySQL credentials:
      `mysql+pymysql://<user>:<password>@<host>:<port>/<db_name>`
      *(Example: mysql+pymysql://root:password@localhost:3306/crop_tracker)*

## 🗄️ Database Initialization & Seeding

To create the required tables and populate your database with initial data from `app/db/mock_data.py`, run:

```bash
python -m app.db.init_db
```
This script will:
- Automatically create the `crops`, `news`, `weather_impact`, and `price_alerts` tables.
- Insert the default mock datasets into your MySQL instance.

## 🏃 Running the Backend

Start the FastAPI server using the execution script:

```bash
python run.py
```

The server will be live at: **`http://127.0.0.1:8000`**

## 📖 API Documentation

Access the interactive API docs to explore and test the endpoints:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── endpoints/       # Crops, News, Weather, and Alerts routers
│   │   └── api.py           # Core API router aggregator
│   ├── db/
│   │   ├── database.py      # SQLAlchemy connection setup
│   │   ├── models.py        # SQLAlchemy ORM models
│   │   ├── mock_data.py     # Initial dataset for seeding
│   │   └── init_db.py       # Table creation & seeding script
│   ├── models/
│   │   └── schemas.py       # Pydantic response/request schemas
│   └── main.py              # FastAPI app setup & CORS config
├── .env                     # Database configuration (IMPORTANT)
├── requirements.txt         # Python dependencies
└── run.py                   # Server execution script
```
