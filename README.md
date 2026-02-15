# Proto CRM Backend

Generic FastAPI backend skeleton inspired by `ab-backend`.

## Project Structure

```text
app/
├── configs/          # Configuration files (json, yaml, etc.)
├── core/             # Core functionality (config, database, security)
├── models/           # SQLAlchemy models
├── routers/          # API routes
├── schemas/          # Pydantic schemas (request/response models)
├── services/         # Business logic
├── utils/            # Utility functions
└── tests/            # Pytest tests
alembic/              # Database migrations
run.py                # Entry point for development
requirements.txt      # Project dependencies
.env                  # Environment variables
.gitignore            # Git ignore file
```

## Getting Started

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:8000`.
Swagger UI: `http://localhost:8000/docs`.
