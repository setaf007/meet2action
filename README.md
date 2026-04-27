# Meet2Action

Meet2Action is an AI meeting-to-action assistant that turns meeting transcripts or notes into structured outputs such as summaries, decisions, action items, owners, due dates, blockers, and follow-ups. The product is positioned as a meeting-to-execution tool rather than just a transcript viewer.

## Tech Stack

- Frontend: Next.js + TypeScript + Tailwind CSS 
- Backend: FastAPI 
- Database: PostgreSQL 
- Auth: Supabase Auth 
- Storage: Supabase Storage

## Project Structure

```txt
meet2action/
  frontend/
  backend/
  docs/
  .gitignore
  README.md
```

## Local Development

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

```txt
http://localhost:3000
```

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at:

```txt
http://127.0.0.1:8000
```

Health check endpoint:

```txt
GET /health
```