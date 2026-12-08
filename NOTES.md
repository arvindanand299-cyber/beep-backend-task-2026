
# Notes

- Fixed city normalization to ignore case and apply city aliases.
- Fixed minimum experience calculation to use the lowest number.
- Fixed duplicate detection to ignore case and tracking parameters.
- Added search() with city, role and fresher filters.
- Added FastAPI GET /jobs endpoint.
- Results are sorted by posted_on, newest first.
- Used FastAPI and Uvicorn for the HTTP API.
- Removed no test files or original job data.
