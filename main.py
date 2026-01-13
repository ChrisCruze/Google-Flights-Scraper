"""
Google Flights Scraper - MVP Entry Point

This is the single entry point for the flight scraper application.
Run with: python main.py
"""

from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Google Flights Scraper")

# In-memory data structures (temporary until persistence is added)
flights_cache = {}

@app.get("/")
async def health_check():
    """Minimal health check endpoint"""
    return {
        "status": "ok",
        "service": "Google Flights Scraper",
        "version": "0.1.0"
    }

@app.get("/flights")
async def get_flights():
    """Placeholder for flight data retrieval"""
    return {
        "message": "Flight scraping endpoint - to be implemented",
        "cached_flights": len(flights_cache)
    }

# TODO: Add flight scraping logic
# TODO: Add data persistence layer (database)
# TODO: Add authentication
# TODO: Add background task scheduling for periodic scraping
# TODO: Add error handling and logging

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
