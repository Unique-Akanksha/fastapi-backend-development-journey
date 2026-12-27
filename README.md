# FastAPI Backend Development Journey

## Day 1 – First FastAPI CRUD API

This is my first backend project using Python and FastAPI. I built a basic REST API to perform CRUD (Create, Read, Update, Delete) operations on users.

### Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

### Features
- Create a new user
- Fetch all users
- Fetch a user by ID
- Update user details
- Delete a user
- Automatic user ID generation
- Request body validation using Pydantic

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/users` | Create a user |
| GET | `/users` | Get all users |
| GET | `/users/{user_id}` | Get user by ID |
| PUT | `/users/{user_id}` | Update user |
| DELETE | `/users/{user_id}` | Delete user |

### Installation

Install the required packages:

```bash
pip install fastapi "uvicorn[standard]"
```

### Run the Application

```bash
python -m uvicorn main:app --reload
```

### API Documentation

After starting the server, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Storage

Currently, user data is stored in an in-memory Python list. Data will reset when the server restarts.

### Learning Goals
- Understand FastAPI fundamentals
- Build REST APIs
- Understand HTTP methods
- Work with request body validation
- Practise CRUD operations

### Upcoming Improvements
- PostgreSQL database integration
- SQLAlchemy ORM
- Project structure with routes, schemas and services
- Error handling and validation