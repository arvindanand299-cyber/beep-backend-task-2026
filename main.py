from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Job Feed API is running"}

@app.get("/jobs")
def get_jobs(city: str = None, q: str = None, fresher_only: bool = True):
    jobs = load()
    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )
    return results