# Verification

Intentional application defect: backend/app/main.py routes /health and task endpoints through require_task_store(), which unconditionally raises RuntimeError because task-store initialization is absent. This is an application defect, not a Docker or environment issue. Backend test proves /health and GET /api/tasks return HTTP 500. Preserve the defect. Both Dockerfiles should build; the frontend test covers its unavailable state.
