# Product Browser API

A FastAPI backend that manages 200,000+ products using PostgreSQL.

## Features

- FastAPI
- PostgreSQL (Neon)
- SQLAlchemy ORM
- Cursor Pagination
- Category Filter
- Product Search
- Swagger Documentation

## Installation

```bash
git clone <repo>
cd product-browser-backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python -m uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

## Database

PostgreSQL (Neon)

Products Seeded

200,000