import pytest
from app import create_app, db

@pytest.fixture()
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "WTF_CSRF_ENABLED": False,
        "SECRET_KEY": "test"
    })
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.session.remove()
        db.drop_all()

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Shrunify Assistant" in response.data

def test_chat_returns_admission_answer(client):
    response = client.post("/api/chat", json={"message": "How do I apply for admission?"})
    assert response.status_code == 200
    assert "admission" in response.get_json()["reply"].lower()

def test_chat_rejects_empty_message(client):
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 400

def test_admin_page_loads(client):
    response = client.get("/admin")
    assert response.status_code == 200
    assert b"Campus knowledge base" in response.data
