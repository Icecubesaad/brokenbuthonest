# BrokenButHonest

Synthetic React + FastAPI task tracker. The UI reports task service status; the backend intentionally contains a documented application defect.

## Local run

Python 3.12+: in backend, install requirements and run `uvicorn app.main:app --reload --port 4400`. Node.js 22+: in frontend, run `npm install && npm run dev`. Set `VITE_API_URL` to change the API origin; default is localhost:4400. `docker compose up --build` serves frontend on port 8080 and API on 4400. Run backend tests with pytest and frontend test with npm test. See VERIFICATION.md. Use synthetic data only.
