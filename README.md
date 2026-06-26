# Product Browser API

A FastAPI backend for browsing and searching over **200,000+ products** stored in a PostgreSQL database.

## Features

- FastAPI REST API
- PostgreSQL (Neon)
- SQLAlchemy ORM
- Cursor-based Pagination
- Product Name Search
- Category Filtering
- Swagger API Documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL (Neon)
- Faker
- Uvicorn

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd product-browser-backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add:

```env
DATABASE_URL=postgresql://username:password@host/database?sslmode=require
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

## Database

- PostgreSQL (Neon)
- 200,000+ seeded products

## API Endpoint

### Get Products

```
GET /products
```

Supports:

- Cursor-based pagination
- Product name search
- Category filtering

## Author

Faizan Ansari