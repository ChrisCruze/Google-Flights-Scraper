# Flight Scraper MVP Instructions

## Core Principle
Prioritize momentum over premature abstraction with a strict four-file structure.

## Directory Structure
```
Google-Flights-Scraper/
├── README.md
├── main.py
├── requirements.txt
└── .gitignore
```

## File Roles

### README.md
- Define explicit build order: main.py → requirements.txt → .gitignore
- Specify how to run the app
- Include virtual environment setup
- Document just-in-time dependency addition

### main.py
- Single entry point, runnable via `python main.py`
- Include minimal health check endpoint
- No database, auth, or background jobs initially
- In-memory data structures only
- Use TODO comments for future expansion points

### requirements.txt
- Start empty
- Add dependencies ONLY when needed by main.py
- Pin versions after MVP stabilizes

### .gitignore
- Python artifacts: `__pycache__/`, `*.pyc`, `*.pyo`
- Virtual envs: `.venv/`, `venv/`
- Environment files: `.env`
- OS/editor: `.DS_Store`, `.swp`, `.idea/`, `.vscode/`

## Mental Model
"One file runs the app. One file explains the app. One file lists dependencies. One file keeps the repo clean."
