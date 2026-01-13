# Google Flights Scraper

A minimal MVP for scraping Google Flights data using a disciplined four-file architecture.

## Build Order

Follow this exact sequence:

1. **main.py** - Core application logic (already exists)
2. **requirements.txt** - Dependencies added just-in-time (starts empty)
3. **.gitignore** - Repository hygiene (already configured)

## Setup

### 1. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 2. Install Dependencies

Dependencies are added to `requirements.txt` **only when actually needed** by main.py.

Currently required:
```bash
pip install fastapi uvicorn
```

After installing, update requirements.txt:
```bash
pip freeze > requirements.txt
```

### 3. Run the Application

```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

- Health check: `http://localhost:8000/`
- API docs: `http://localhost:8000/docs`

## Development Philosophy

**Just-in-Time Dependencies**: Add packages to requirements.txt only when your code actually imports them. No speculative installations.

**Minimal Viable Product**: The current implementation includes:
- ✅ Health check endpoint
- ✅ Placeholder flight data endpoint
- ✅ In-memory data structures

**Future Expansion Points** (marked with TODO in main.py):
- Flight scraping logic
- Data persistence (database)
- Authentication
- Background task scheduling
- Error handling and logging

## Project Structure

```
Google-Flights-Scraper/
├── README.md           # This file - orientation and instructions
├── main.py             # Single entry point and execution core
├── requirements.txt    # Just-in-time dependency list
├── .gitignore         # Repository hygiene rules
└── Sources/           # Reference documentation
    └── flight-scraper-instructions.md
```

## Reference

See `Sources/flight-scraper-instructions.md` for the architectural principles guiding this project.