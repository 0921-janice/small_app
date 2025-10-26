"""
Simple tests for the task manager application
"""

import json
from app import app, tasks

def test_get_tasks():
    """Test getting all tasks"""
    with app.test_client() as client:
        response = client.get('/api/tasks')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'tasks' in data
        print("✓ Test passed: Get all tasks")

def test_create_task():
    """Test creating a new task"""
    with app.test_client() as client:
        new_task = {
            "title": "Test Task",
            "description": "This is a test",
            "status": "open"
        }
        response = client.post('/api/tasks',
                              data=json.dumps(new_task),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == "Test Task"
        print("✓ Test passed: Create task")

if __name__ == '__main__':
    test_get_tasks()
    test_create_task()
    print("\nAll tests passed!")

