import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_create_task(client):
    response = client.post('/tasks', json={'title': 'Test Task', 'completed': False})
    assert response.status_code == 201
    assert 'id' in response.get_json()

def test_get_task(client):
    response = client.post('/tasks', json={'title': 'Test Task 2', 'completed': False})
    task_id = response.get_json()['id']
    response = client.get(f'/tasks/{task_id}')
    assert response.status_code == 200
    assert response.get_json()['title'] == 'Test Task 2'

def test_update_task(client):
    response = client.post('/tasks', json={'title': 'Task to update', 'completed': False})
    task_id = response.get_json()['id']
    response = client.put(f'/tasks/{task_id}', json={'completed': True})
    assert response.status_code == 200
    assert response.get_json()['completed'] is True

def test_delete_task(client):
    response = client.post('/tasks', json={'title': 'Task to delete', 'completed': False})
    task_id = response.get_json()['id']
    response = client.delete(f'/tasks/{task_id}')
    assert response.status_code == 200
    response = client.get(f'/tasks/{task_id}')
    assert response.status_code == 404