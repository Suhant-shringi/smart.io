from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_student():
    response = client.post("/students", json={
        "name": "Test User",
        "email": "test@example.com",
        "age": 20
    })
    assert response.status_code == 201

def test_get_students():
    response = client.get("/students")
    assert response.status_code in [200, 404]

def test_delete_student():
    response = client.delete("/students/0")
    assert response.status_code in [200, 404]
