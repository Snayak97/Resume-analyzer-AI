User uploads resume
  ↓
FastAPI returns task_id instantly
  ↓
Celery worker picks task
  ↓
LLM processes resume
  ↓
Result stored in Redis
  ↓
Frontend polls result API