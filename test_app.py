import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_signup_login(client):
    response = client.post("/signup", data={"username":"test","password":"123"})
    assert response.status_code == 302
    response = client.post("/login", data={"username":"test","password":"123"})
    assert response.status_code == 302
