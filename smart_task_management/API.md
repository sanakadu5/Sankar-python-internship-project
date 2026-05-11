# API Reference - Smart Task Management System

## Base URL
```
http://localhost:5000/api
```

## Authentication

All API endpoints (except `/auth`) require authentication. Include session cookies in requests.

### Authentication Endpoints

#### Register
```
POST /auth/register
Content-Type: application/x-www-form-urlencoded

username=testuser&email=test@example.com&password=password123&confirm_password=password123
```

**Response (Success):**
```
Redirect to /auth/login with success message
```

#### Login
```
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=testuser&password=password123&remember_me=on
```

**Response (Success):**
```
Redirect to /dashboard with success message
```

#### Logout
```
GET /auth/logout
```

**Response:**
```
Redirect to /auth/login with logout message
```

---

## Task Endpoints

### 1. Create Task

**Request:**
```
POST /api/tasks
Content-Type: application/json

{
  "title": "Complete project documentation",
  "description": "Write comprehensive documentation for the project",
  "priority": "high",
  "due_date": "2024-12-31T23:59:59"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "message": "Task added successfully",
  "task": {
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive documentation for the project",
    "priority": "high",
    "status": "pending",
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:00:00",
    "due_date": "2024-12-31T23:59:59",
    "user_id": 1
  }
}
```

**Error (400 Bad Request):**
```json
{
  "error": "Title is required"
}
```

---

### 2. Get All Tasks

**Request:**
```
GET /api/tasks
```

**Response (200 OK):**
```json
{
  "success": true,
  "tasks": [
    {
      "id": 1,
      "title": "Task 1",
      "description": "Description",
      "priority": "high",
      "status": "pending",
      "created_at": "2024-01-01T12:00:00",
      "updated_at": "2024-01-01T12:00:00",
      "due_date": "2024-12-31T23:59:59",
      "user_id": 1
    },
    {
      "id": 2,
      "title": "Task 2",
      "description": "Another task",
      "priority": "medium",
      "status": "in_progress",
      "created_at": "2024-01-02T10:30:00",
      "updated_at": "2024-01-02T14:00:00",
      "due_date": null,
      "user_id": 1
    }
  ]
}
```

---

### 3. Get Single Task

**Request:**
```
GET /api/tasks/{task_id}
```

**Example:**
```
GET /api/tasks/1
```

**Response (200 OK):**
```json
{
  "success": true,
  "task": {
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive documentation",
    "priority": "high",
    "status": "pending",
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:00:00",
    "due_date": "2024-12-31T23:59:59",
    "user_id": 1
  }
}
```

**Error (404 Not Found):**
```json
{
  "error": "Task not found"
}
```

---

### 4. Update Task

**Request:**
```
PUT /api/tasks/{task_id}
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "priority": "medium",
  "status": "in_progress",
  "due_date": "2024-12-15T18:00:00"
}
```

**Notes:**
- All fields are optional
- Only provided fields will be updated
- Valid priorities: `low`, `medium`, `high`, `critical`
- Valid statuses: `pending`, `in_progress`, `completed`, `cancelled`

**Response (200 OK):**
```json
{
  "success": true,
  "message": "Task updated successfully",
  "task": {
    "id": 1,
    "title": "Updated title",
    "description": "Updated description",
    "priority": "medium",
    "status": "in_progress",
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T13:30:00",
    "due_date": "2024-12-15T18:00:00",
    "user_id": 1
  }
}
```

---

### 5. Delete Task

**Request:**
```
DELETE /api/tasks/{task_id}
```

**Example:**
```
DELETE /api/tasks/1
```

**Response (200 OK):**
```json
{
  "success": true,
  "message": "Task deleted successfully"
}
```

**Error (404 Not Found):**
```json
{
  "error": "Task not found"
}
```

---

## Analytics Endpoint

### Get Analytics

**Request:**
```
GET /api/analytics
```

**Response (200 OK):**
```json
{
  "success": true,
  "total_tasks": 15,
  "completed_tasks": 8,
  "pending_tasks": 4,
  "in_progress_tasks": 3,
  "completion_percentage": 53.33,
  "task_by_priority": {
    "low": 3,
    "medium": 7,
    "high": 4,
    "critical": 1
  },
  "task_by_status": {
    "pending": 4,
    "in_progress": 3,
    "completed": 8,
    "cancelled": 0
  }
}
```

**When no tasks exist (200 OK):**
```json
{
  "success": true,
  "total_tasks": 0,
  "completed_tasks": 0,
  "pending_tasks": 0,
  "in_progress_tasks": 0,
  "completion_percentage": 0,
  "task_by_priority": {},
  "task_by_status": {}
}
```

---

## WebSocket Events

### Client-Side Events

#### Connect
```javascript
const socket = io();
socket.on('connect', () => {
  console.log('Connected to server');
});
```

#### Join Room
```javascript
socket.emit('join', {});
```

#### Leave Room
```javascript
socket.emit('leave', {});
```

### Server-Side Events

#### Task Added
```javascript
socket.on('task_added', (data) => {
  console.log('New task:', data.task);
});
```

#### Task Updated
```javascript
socket.on('task_updated', (data) => {
  console.log('Updated task:', data.task);
});
```

#### Task Deleted
```javascript
socket.on('task_deleted', (data) => {
  console.log('Deleted task ID:', data.task_id);
});
```

#### Status
```javascript
socket.on('status', (data) => {
  console.log('Status:', data.data);
});
```

---

## Error Codes

| Code | Message | Solution |
|------|---------|----------|
| 400 | Bad Request | Check request format and parameters |
| 401 | Unauthorized | Log in to access this resource |
| 404 | Not Found | Resource doesn't exist |
| 500 | Internal Server Error | Contact support |

---

## Rate Limiting

Currently not implemented. Can be added using:
- Flask-Limiter
- API Keys
- IP-based throttling

---

## Example Requests

### Using cURL

```bash
# Login
curl -c cookies.txt -X POST http://localhost:5000/auth/login \
  -d "username=testuser&password=password123"

# Create task
curl -b cookies.txt -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"My Task","priority":"high"}'

# Get all tasks
curl -b cookies.txt http://localhost:5000/api/tasks

# Get analytics
curl -b cookies.txt http://localhost:5000/api/analytics
```

### Using Python Requests

```python
import requests

session = requests.Session()

# Login
session.post('http://localhost:5000/auth/login', data={
    'username': 'testuser',
    'password': 'password123'
})

# Create task
response = session.post('http://localhost:5000/api/tasks', json={
    'title': 'My Task',
    'priority': 'high'
})
print(response.json())

# Get tasks
response = session.get('http://localhost:5000/api/tasks')
print(response.json())

# Get analytics
response = session.get('http://localhost:5000/api/analytics')
print(response.json())
```

### Using JavaScript Fetch

```javascript
// Login
fetch('http://localhost:5000/auth/login', {
  method: 'POST',
  headers: {'Content-Type': 'application/x-www-form-urlencoded'},
  body: new URLSearchParams({
    username: 'testuser',
    password: 'password123'
  })
});

// Create task
fetch('http://localhost:5000/api/tasks', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    title: 'My Task',
    priority: 'high'
  })
})
.then(r => r.json())
.then(data => console.log(data));

// Get tasks
fetch('http://localhost:5000/api/tasks')
  .then(r => r.json())
  .then(data => console.log(data));
```

---

## Pagination (Future Enhancement)

Pagination can be added using query parameters:

```
GET /api/tasks?page=1&per_page=10
```

---

## Filtering (Future Enhancement)

Filtering can be added using query parameters:

```
GET /api/tasks?priority=high&status=pending
```

---

## Sorting (Future Enhancement)

Sorting can be added using query parameters:

```
GET /api/tasks?sort=-created_at
```

---

For more help, see [README.md](README.md) or [SETUP.md](SETUP.md)
