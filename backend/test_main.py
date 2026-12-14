from fastapi.testclient import TestClient
from app.main import app
def test_intentional_initialization_bug_returns_500():
 c=TestClient(app,raise_server_exceptions=False)
 assert c.get('/health').status_code==500
 assert c.get('/api/tasks').status_code==500
