# Setup Guide - Smart Task Management System

## Quick Start (5 minutes)

### Windows Users

#### 1. Install Python
Download from https://www.python.org/downloads/ (Python 3.8+)
- Check "Add Python to PATH" during installation

#### 2. Install PostgreSQL
Download from https://www.postgresql.org/download/windows/
- Default installation is fine
- Note: username (default: postgres) and password for later

#### 3. Create Database
Open PostgreSQL command line (psql):
```bash
createdb task_management
```

Or using pgAdmin GUI:
- Right-click on "Databases" → Create → Database
- Name: `task_management`

#### 4. Clone/Navigate to Project
```bash
cd smart_task_management
```

#### 5. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

#### 6. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 7. Configure Database
Create `.env` file:
```
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/task_management
```

Replace `your_password` with your PostgreSQL password.

#### 8. Initialize Database
```bash
python manage.py init-db
# Or with sample data:
python manage.py seed-db
```

#### 9. Run Application
```bash
python run.py
```

Visit: **http://localhost:5000**

---

### macOS Users

#### 1. Install Homebrew (if not installed)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### 2. Install Python
```bash
brew install python3
```

#### 3. Install PostgreSQL
```bash
brew install postgresql
brew services start postgresql
```

#### 4. Create Database
```bash
createdb task_management
```

#### 5-9. Same as Windows (Steps 4-8)
```bash
cd smart_task_management
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env file with your database URL
nano .env

python manage.py init-db
python run.py
```

---

### Linux Users (Ubuntu/Debian)

#### 1. Install Python
```bash
sudo apt-get update
sudo apt-get install python3 python3-venv python3-pip
```

#### 2. Install PostgreSQL
```bash
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

#### 3. Create Database
```bash
sudo -u postgres createdb task_management
```

#### 4-9. Same as macOS (Steps 5-9)
```bash
cd smart_task_management
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
nano .env
python manage.py init-db
python run.py
```

---

## Environment Variables (.env)

```
# Flask Configuration
FLASK_ENV=development          # development or production
FLASK_APP=run.py

# Security
SECRET_KEY=your-secret-key     # Change this to a random string

# Database
DATABASE_URL=postgresql://username:password@localhost:5432/task_management
```

### Generate Secret Key
```python
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## Database Management

### Initialize Database
```bash
python manage.py init-db
```

### Seed with Sample Data
```bash
python manage.py seed-db
```

### Create Admin User
```bash
python manage.py create-admin
# Follow prompts to enter username, email, and password
```

### Drop All Tables (WARNING!)
```bash
python manage.py drop-db
```

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask'`
**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: `ERROR: could not open server certificate file "/etc/ssl/certs/server.crt"`
**Solution**: PostgreSQL SSL issue
```bash
# In .env, use:
DATABASE_URL=postgresql://username:password@localhost:5432/task_management?sslmode=disable
```

### Issue: `psycopg2.OperationalError: FATAL: password authentication failed`
**Solution**: Wrong password
- Verify PostgreSQL credentials
- Reset PostgreSQL password if needed

### Issue: Port 5000 is already in use
**Solution**: Change port in `run.py` or kill the process:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### Issue: Virtual Environment not activating
**Solution**:
```bash
# Windows
venv\Scripts\activate.bat

# macOS/Linux
source venv/bin/activate
```

---

## Testing

Run tests:
```bash
python -m pytest tests.py -v
```

Or using unittest:
```bash
python tests.py
```

---

## Development Workflow

1. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. **Run the application**
   ```bash
   python run.py
   ```

3. **Create a user account** at http://localhost:5000/auth/register

4. **Start using the application!**

---

## Production Deployment

See `DEPLOYMENT.md` for production setup instructions.

---

## Additional Resources

- Flask Documentation: https://flask.palletsprojects.com/
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/
- Socket.IO Documentation: https://python-socketio.readthedocs.io/

---

Need help? Check the README.md or DEPLOYMENT.md files.
