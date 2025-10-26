"""
Database module for task management
Uses SQLite for persistent storage
"""

import sqlite3
from datetime import datetime
from contextlib import contextmanager

DB_PATH = 'tasks.db'

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    """Initialize the database and create tables"""
    with get_db_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT NOT NULL DEFAULT 'open',
                created_at TEXT NOT NULL
            )
        ''')
        
        # Insert initial data if table is empty
        cursor = conn.execute('SELECT COUNT(*) as count FROM tasks')
        if cursor.fetchone()['count'] == 0:
            initial_tasks = [
                ("Implement user authentication", "Add login and signup functionality", "open", "2024-01-15T10:00:00"),
                ("Add task filtering", "Allow users to filter tasks by status", "in_progress", "2024-01-16T14:30:00"),
                ("Setup database", "Replace in-memory storage with PostgreSQL", "open", "2024-01-17T09:15:00")
            ]
            conn.executemany(
                'INSERT INTO tasks (title, description, status, created_at) VALUES (?, ?, ?, ?)',
                initial_tasks
            )

def get_all_tasks():
    """Get all tasks from database"""
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM tasks ORDER BY id')
        tasks = []
        for row in cursor.fetchall():
            tasks.append({
                'id': row['id'],
                'title': row['title'],
                'description': row['description'],
                'status': row['status'],
                'created_at': row['created_at']
            })
        return tasks

def get_task_by_id(task_id):
    """Get a task by ID"""
    with get_db_connection() as conn:
        cursor = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        if row:
            return {
                'id': row['id'],
                'title': row['title'],
                'description': row['description'],
                'status': row['status'],
                'created_at': row['created_at']
            }
        return None

def create_task(title, description, status='open'):
    """Create a new task"""
    with get_db_connection() as conn:
        created_at = datetime.now().isoformat()
        cursor = conn.execute(
            'INSERT INTO tasks (title, description, status, created_at) VALUES (?, ?, ?, ?)',
            (title, description, status, created_at)
        )
        task_id = cursor.lastrowid
        return get_task_by_id(task_id)

def update_task(task_id, **kwargs):
    """Update a task"""
    with get_db_connection() as conn:
        # Build update query dynamically
        updates = []
        values = []
        for key, value in kwargs.items():
            if key in ['title', 'description', 'status']:
                updates.append(f"{key} = ?")
                values.append(value)
        
        if not updates:
            return get_task_by_id(task_id)
        
        values.append(task_id)
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        conn.execute(query, values)
        return get_task_by_id(task_id)

def delete_task(task_id):
    """Delete a task"""
    with get_db_connection() as conn:
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))

