# Daanguru FastAPI

A modern, production-ready FastAPI application for the Daanguru platform with async support, database integration, and comprehensive logging.

## Features

- 🚀 **FastAPI Framework** - High-performance async Python web framework
- 🔄 **CORS Support** - Pre-configured Cross-Origin Resource Sharing middleware
- 📊 **Database Integration** - SQLAlchemy ORM with async PostgreSQL support
- 🔐 **Data Validation** - Pydantic for request/response validation
- 📝 **Database Migrations** - Alembic for schema version control
- 📋 **Logging** - Loguru for structured logging
- 📚 **Auto Documentation** - Interactive Swagger UI and ReDoc

## Tech Stack

- **Python 3.13+**
- **FastAPI 0.113.0** - Web framework
- **SQLAlchemy** - ORM with async support
- **PostgreSQL** - Database (asyncpg driver)
- **Alembic** - Database migrations
- **Pydantic 2.8.0** - Data validation
- **Loguru** - Logging
- **Uvicorn** - ASGI server

## Project Structure

```
daanguru-fast-api/
├── app/                    # Application package
│   ├── __init__.py
│   ├── main.py            # FastAPI application entry point
│   ├── db.py              # Database configuration
│   ├── core/              # Core utilities and config
│   ├── models/            # SQLAlchemy database models
│   ├── schemas/           # Pydantic request/response schemas
│   ├── routers/           # API route handlers
│   └── services/          # Business logic layer
├── db/                    # Database related files
├── logs/                  # Application logs
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Getting Started

### Prerequisites

- Python 3.13 or higher
- PostgreSQL database
- pip or virtual environment manager

### Installation

1. **Clone or navigate to the project**

```bash
cd daanguru-fast-api
```

2. **Create and activate virtual environment**

```bash
# Using venv
python3 -m venv rohan
source rohan/bin/activate  # On macOS/Linux
# rohan\Scripts\activate  # On Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

```bash
# Create a .env file in the project root
# Add your database URL and other configuration
DATABASE_URL=postgresql+asyncpg://user:password@localhost/daanguru_db
```

5. **Initialize database**

```bash
# Run Alembic migrations
alembic upgrade head
```

## Running the Application

### Development Server

```bash
uvicorn app.main:app --reload --host localhost --port 8000
```

The API will be available at `http://localhost:8000`

### Production Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

Once the server is running, access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **Root Endpoint**: `http://localhost:8000/`

## Project Features

### CORS Configuration

CORS is pre-configured to allow:

- All origins (`*`)
- All HTTP methods
- Credentials and authentication headers
- All custom headers

⚠️ **Note**: In production, restrict `allow_origins` to specific domains for security.

### Database Integration

The project uses:

- **SQLAlchemy** for ORM operations
- **asyncpg** for async PostgreSQL driver
- **Alembic** for managing database schema migrations

### Logging

Loguru is integrated for structured logging throughout the application. Logs are configured to help with debugging and monitoring.

## Development Workflow

### Creating New Endpoints

1. Create route files in `app/routers/`
2. Define data schemas in `app/schemas/`
3. Implement business logic in `app/services/`
4. Include routes in `app/main.py`

### Database Models

Define your database models in `app/models/` using SQLAlchemy ORM syntax.

### Migrations

Generate and run database migrations:

```bash
# Create new migration
alembic revision --autogenerate -m "Add new table"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

## Environment Variables

Create a `.env` file in the project root with:

```
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/database_name
LOG_LEVEL=INFO
DEBUG=False
```

## Troubleshooting

### Virtual Environment Issues

```bash
# If activation fails, try creating a fresh virtual environment
python3 -m venv rohan
source rohan/bin/activate
```

### Database Connection Errors

- Verify PostgreSQL is running
- Check DATABASE_URL is correctly formatted
- Ensure database user has proper permissions

### Port Already in Use

```bash
# Use a different port
uvicorn app.main:app --port 8000
```

## Contributing

1. Create a feature branch
2. Make your changes following the existing code structure
3. Ensure all dependencies in `requirements.txt` are documented
4. Test the API endpoints
5. Submit your changes

## Next Steps

- [ ] Set up environment variables and database
- [ ] Run database migrations
- [ ] Start the development server
- [ ] Explore API documentation at `/docs`
- [ ] Begin implementing business logic

## Support

For issues or questions, contact: support@daanguru.com

## License

Proprietary - Daanguru Platform

---

**Last Updated**: May 2026
