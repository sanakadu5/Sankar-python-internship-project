# Smart Task Management System

A comprehensive Python-based web application built with Flask for managing tasks efficiently. This system provides real-time task updates, analytics, and a clean, responsive user interface.

## Features

### 1. **Authentication System**
- User Registration with email validation
- Secure Login with password hashing
- Logout functionality
- Session management with Flask-Login

### 2. **REST API**
Complete RESTful API for task management:
- **POST** `/api/tasks` - Create a new task
- **GET** `/api/tasks` - Retrieve all tasks for the current user
- **GET** `/api/tasks/<id>` - Get a specific task
- **PUT** `/api/tasks/<id>` - Update a task
- **DELETE** `/api/tasks/<id>` - Delete a task
- **GET** `/api/analytics` - Get analytics data

### 3. **Task Management**
Each task contains:
- Title (required)
- Description (optional)
- Priority (low, medium, high, critical)
- Status (pending, in_progress, completed, cancelled)
- Due Date (optional)
- Created/Updated timestamps

### 4. **PostgreSQL Database**
- User table for authentication
- Task table with proper indexing
- Foreign key relationships
- Proper data validation and constraints

### 5. **Analytics Module**
Using Pandas & NumPy:
- Total tasks count
- Completed tasks count
- Pending tasks count
- In-progress tasks count
- Completion percentage
- Tasks grouped by priority
- Tasks grouped by status

### 6. **WebSocket Support**
Real-time features:
- Live task updates (add, update, delete)
- User-specific rooms for notifications
- Instant synchronization across multiple browser windows

### 7. **Responsive UI**
- Clean, modern HTML/CSS interface
- Mobile-responsive design
- Real-time task list updates
- Filter tasks by status
- Beautiful analytics dashboard

## Technical Stack

- **Backend**: Flask 2.3.3
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: Flask-Login
- **Real-time**: Flask-SocketIO
- **Data Analysis**: Pandas, NumPy
- **Frontend**: HTML5, CSS3, JavaScript
- **Security**: Werkzeug (password hashing)

## Project Structure

```
smart_task_management/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models.py                # Database models (User, Task)
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Application styles
│   │   └── js/
│   │       └── dashboard.js     # Frontend logic
│   ├── templates/
│   │   ├── base.html            # Base template
│   │   ├── login.html           # Login page
│   │   ├── register.html        # Registration page
│   │   └── dashboard.html       # Main dashboard
│   └── routes/
│       ├── auth.py              # Authentication routes
│       ├── api.py               # API routes
│       ├── main.py              # Main routes
│       └── websocket.py         # WebSocket handlers
├── config.py                    # Configuration settings
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables example
└── README.md                    # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### Step 1: Clone Repository or Create Project
```bash
cd smart_task_management
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup PostgreSQL Database
```bash
# Create a new PostgreSQL database
createdb task_management

# Or using PostgreSQL GUI
```

### Step 5: Configure Environment Variables
```bash
# Copy .env.example to .env
cp .env.example .env

# Edit .env with your settings
# Update DATABASE_URL with your PostgreSQL credentials
```

Example `.env`:
```
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/task_management
```

### Step 6: Initialize Database
```bash
# The database tables will be created automatically when you first run the app
# Or manually run:
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
>>>     db.create_all()
>>>     print("Database tables created!")
>>> exit()
```

### Step 7: Run Application
```bash
python run.py
```

The application will be available at: `http://localhost:5000`

## Usage Guide

### 1. **Register Account**
- Go to Registration page
- Enter username, email, and password
- Click Register

### 2. **Login**
- Use your credentials to login
- Check "Remember me" to stay logged in

### 3. **Add Tasks**
- Enter task title (required)
- Add description (optional)
- Set priority level
- Set due date (optional)
- Click "Add Task"

### 4. **Manage Tasks**
- View all tasks in the dashboard
- Update task status by clicking "Edit"
- Mark tasks as complete using "✓ Complete" button
- Delete tasks with "Delete" button

### 5. **Filter Tasks**
- Use filter buttons to view tasks by status
- Options: All, Pending, In Progress, Completed

### 6. **View Analytics**
- See real-time statistics in the dashboard
- Monitor completion percentage
- Track task distribution by priority and status

## API Documentation

### Authentication

#### Register User
```
POST /auth/register
Content-Type: application/x-www-form-urlencoded

username=testuser&email=test@example.com&password=password123&confirm_password=password123
```

#### Login
```
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=testuser&password=password123
```

#### Logout
```
GET /auth/logout
```

### Tasks API

#### Create Task
```
POST /api/tasks
Content-Type: application/json

{
  "title": "Complete project",
  "description": "Finish the task management system",
  "priority": "high",
  "due_date": "2024-12-31T23:59:59"
}
```

#### Get All Tasks
```
GET /api/tasks
```

Response:
```json
{
  "success": true,
  "tasks": [
    {
      "id": 1,
      "title": "Task Title",
      "description": "Task Description",
      "priority": "high",
      "status": "pending",
      "created_at": "2024-01-01T12:00:00",
      "updated_at": "2024-01-01T12:00:00",
      "due_date": "2024-12-31T23:59:59",
      "user_id": 1
    }
  ]
}
```

#### Get Single Task
```
GET /api/tasks/{task_id}
```

#### Update Task
```
PUT /api/tasks/{task_id}
Content-Type: application/json

{
  "title": "Updated title",
  "status": "completed",
  "priority": "medium"
}
```

#### Delete Task
```
DELETE /api/tasks/{task_id}
```

#### Get Analytics
```
GET /api/analytics
```

Response:
```json
{
  "success": true,
  "total_tasks": 10,
  "completed_tasks": 5,
  "pending_tasks": 3,
  "in_progress_tasks": 2,
  "completion_percentage": 50.0,
  "task_by_priority": {
    "high": 2,
    "medium": 5,
    "low": 3
  },
  "task_by_status": {
    "completed": 5,
    "pending": 3,
    "in_progress": 2
  }
}
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    priority VARCHAR(20) DEFAULT 'medium',
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    due_date TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
```

## WebSocket Events

### Client to Server
- `connect` - Establish connection
- `join` - Join user-specific room
- `leave` - Leave user room

### Server to Client
- `task_added` - New task created
- `task_updated` - Task modified
- `task_deleted` - Task removed
- `status` - General status updates

## Security Features

1. **Password Security**: Uses Werkzeug secure password hashing
2. **Session Security**: Secure session cookies (HTTPONLY, SECURE flags)
3. **CSRF Protection**: Can be enabled via Flask-WTF
4. **SQL Injection Prevention**: Uses SQLAlchemy ORM
5. **Authentication Required**: Protected endpoints with @login_required
6. **User-specific Data**: Tasks isolated by user ID

## Performance Considerations

1. **Database Indexing**: User_id indexed on tasks table
2. **Lazy Loading**: SQLAlchemy relationships optimized
3. **Caching**: Implement Redis for session caching (optional)
4. **Pagination**: Can be added for large task lists
5. **Query Optimization**: Efficient joins in analytics queries

## Known Limitations & Future Enhancements

1. **Current Limitations**:
   - Single-user editing (no collaborative features)
   - No task attachment support
   - Limited notification system

2. **Future Enhancements**:
   - Task categories/labels
   - Task comments and discussions
   - File attachments
   - Email notifications
   - Mobile app
   - Dark mode
   - Advanced filtering
   - Task templates
   - Recurring tasks

## Troubleshooting

### Issue: Connection to PostgreSQL fails
**Solution**: 
- Verify PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database name, username, and password

### Issue: Module not found errors
**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: Port 5000 already in use
**Solution**:
Change port in run.py or use:
```bash
python run.py --port 5001
```

## Testing

Run tests (when implemented):
```bash
pytest tests/
```

## Contributing

When contributing:
1. Follow PEP 8 style guide
2. Add docstrings to functions
3. Test your changes
4. Update documentation

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, please refer to the documentation or contact the development team.

---

**Created**: 2024
**Version**: 1.0.0
**Status**: Production Ready
