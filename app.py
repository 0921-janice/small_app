"""
Simple Task Management Application
A basic Flask app for managing tasks with a REST API
"""

from flask import Flask, jsonify, request, render_template_string
from datetime import datetime
import json
import os

app = Flask(__name__)

# In-memory storage (for demo purposes)
tasks = [
    {
        "id": 1,
        "title": "Implement user authentication",
        "description": "Add login and signup functionality",
        "status": "open",
        "created_at": "2024-01-15T10:00:00"
    },
    {
        "id": 2,
        "title": "Add task filtering",
        "description": "Allow users to filter tasks by status",
        "status": "in_progress",
        "created_at": "2024-01-16T14:30:00"
    },
    {
        "id": 3,
        "title": "Setup database",
        "description": "Replace in-memory storage with PostgreSQL",
        "status": "open",
        "created_at": "2024-01-17T09:15:00"
    }
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Task Manager</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        h1 {
            color: #333;
        }
        .task {
            background: white;
            padding: 15px;
            margin: 10px 0;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .status {
            display: inline-block;
            padding: 5px 10px;
            border-radius: 3px;
            font-size: 12px;
            font-weight: bold;
        }
        .status.open { background-color: #e3f2fd; color: #1976d2; }
        .status.in_progress { background-color: #fff3e0; color: #f57c00; }
        .status.completed { background-color: #e8f5e9; color: #388e3c; }
    </style>
</head>
<body>
    <h1>Task Manager</h1>
    <div id="tasks">
        {% for task in tasks %}
        <div class="task">
            <h3>{{ task.title }}</h3>
            <p>{{ task.description }}</p>
            <span class="status {{ task.status }}">{{ task.status }}</span>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    """Render the main page with all tasks"""
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks"""
    return jsonify({"tasks": tasks})

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task:
        return jsonify(task)
    return jsonify({"error": "Task not found"}), 404

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    data = request.json
    new_task = {
        "id": max([t["id"] for t in tasks], default=0) + 1,
        "title": data.get("title", ""),
        "description": data.get("description", ""),
        "status": data.get("status", "open"),
        "created_at": datetime.now().isoformat()
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update a task"""
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    
    data = request.json
    task.update(data)
    return jsonify(task)

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message": "Task deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)

