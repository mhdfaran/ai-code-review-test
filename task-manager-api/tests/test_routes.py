import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()

def test_get_tasks(client):
    response = client.get('/tasks')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_create_task(client):
    response = client.post('/tasks', json={'title': 'New task'})
    assert response.status_code == 201
    assert response.json['title'] == 'New task'
