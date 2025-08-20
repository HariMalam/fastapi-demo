# FastAPI Demo Project

This is a demo FastAPI project structured for scalable API development. It demonstrates best practices for organizing a FastAPI application with modular code, database integration, and testing.

## Project Structure

```
my_fastapi_project/
├── Dockerfile
├── README.md
├── requirements.txt
├── app/
│   ├── main.py                # FastAPI app entry point
│   ├── api/                   # API versioning and routing
│   │   └── v1/
│   │       ├── api.py         # API v1 router
│   │       └── endpoints/     # Endpoint modules
│   │           └── item.py    # Item endpoints
│   ├── core/                  # Core settings/config
│   ├── crud/                  # CRUD operations
│   ├── db/                    # Database setup
│   ├── models/                # SQLAlchemy models
│   ├── schemas/               # Pydantic schemas
│   └── utils/                 # Utility functions
└── tests/                     # Test cases
```

## Features
- FastAPI application with modular structure
- API versioning (e.g., `/api/v1`)
- SQLAlchemy models and database session management
- CRUD operations
- Pydantic schemas for data validation
- Custom exception handling
- Docker support
- Unit tests

## Getting Started

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the application
```bash
uvicorn app.main:app --reload
```

The API will be available at [http://localhost:8000](http://localhost:8000)

### 3. Run tests
```bash
pytest
```

### 4. Run with Docker
```bash
docker build -t fastapi-demo .
docker run -d -p 8000:8000 fastapi-demo
```

## API Documentation
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## License
This project is licensed under the MIT License.
