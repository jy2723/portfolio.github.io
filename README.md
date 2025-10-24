## Yashwanth J — Portfolio (React + FastAPI)

### Prerequisites
- Node 18+ (Node 22 LTS recommended)
- Python 3.10+ (system Python ok)

### Backend (FastAPI)
1. Install Python deps (user site-packages):
   ```bash
   python3 -m pip install --user -r backend/requirements.txt
   ```
2. Run the API:
   ```bash
   python3 -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
3. API endpoints:
   - GET `/api/resume`
   - POST `/api/contact`
   - Docs at `/docs`

### Frontend (React + Vite)
1. Install deps:
   ```bash
   npm install --prefix frontend
   ```
2. Dev server:
   ```bash
   npm run -C frontend dev
   ```
3. Build for production:
   ```bash
   npm run -C frontend build
   ```
4. The FastAPI app auto-serves `frontend/dist` if present.

### Configuration
- Frontend reads API base from `VITE_API_BASE` (default `http://localhost:8000`).
  Set in `frontend/.env` if needed.

### Structure
```
backend/         # FastAPI app
frontend/        # React + Vite app
portfolio/       # Original static assets (not used by new stack)
```