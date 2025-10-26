# Simple Task Manager

A lightweight task management application built with Flask.

## Features

- Create, read, update, and delete tasks
- Task status tracking (open, in_progress, completed)
- RESTful API endpoints
- Simple web interface

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to `http://localhost:5000`

## API Endpoints

- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/<id>` - Get a specific task
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task

## Example API Usage

```bash
# Get all tasks
curl http://localhost:5000/api/tasks

# Create a new task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "New Task", "description": "Task description", "status": "open"}'

# Update a task
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

## Known Issues

- Uses in-memory storage (data is lost on restart)
- No user authentication
- No input validation
- No error handling for malformed requests

## License

MIT

