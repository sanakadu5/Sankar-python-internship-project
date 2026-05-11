# Deployment Guide - Smart Task Management System

## Production Deployment

### Prerequisites
- Python 3.8+
- PostgreSQL (managed or self-hosted)
- Web server (Nginx/Apache)
- Application server (Gunicorn)
- Domain name (optional but recommended)
- SSL certificate (Let's Encrypt recommended)

---

## Deployment Options

### Option 1: Traditional VPS/Server Deployment

#### Step 1: Prepare Server
```bash
# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install dependencies
sudo apt-get install -y python3 python3-pip python3-venv python3-dev
sudo apt-get install -y postgresql postgresql-contrib
sudo apt-get install -y nginx
sudo apt-get install -y git
```

#### Step 2: Clone Project
```bash
cd /var/www
sudo git clone <your-repo-url> task_management
sudo chown -R $USER:$USER task_management
cd task_management
```

#### Step 3: Setup Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### Step 4: Configure PostgreSQL
```bash
sudo -u postgres psql
CREATE DATABASE task_management;
CREATE USER task_user WITH PASSWORD 'strong_password';
ALTER ROLE task_user SET client_encoding TO 'utf8';
ALTER ROLE task_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE task_user SET default_transaction_deferrable TO on;
ALTER ROLE task_user SET default_transaction_level TO 'committed';
GRANT ALL PRIVILEGES ON DATABASE task_management TO task_user;
\q
```

#### Step 5: Configure Application
Create `.env` for production:
```bash
nano .env
```

```
FLASK_ENV=production
FLASK_APP=run.py
SECRET_KEY=<generate-strong-secret-key>
DATABASE_URL=postgresql://task_user:strong_password@localhost:5432/task_management
```

Generate secure secret key:
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

#### Step 6: Initialize Database
```bash
source venv/bin/activate
python3 manage.py init-db
python3 manage.py create-admin
```

#### Step 7: Create Systemd Service
```bash
sudo nano /etc/systemd/system/task_management.service
```

Add:
```ini
[Unit]
Description=Smart Task Management System
After=network.target postgresql.service

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/task_management
Environment="PATH=/var/www/task_management/venv/bin"
ExecStart=/var/www/task_management/venv/bin/gunicorn \
    --workers 4 \
    --worker-class eventlet \
    --bind 127.0.0.1:5000 \
    --timeout 60 \
    --access-logfile /var/log/task_management/access.log \
    --error-logfile /var/log/task_management/error.log \
    run:app

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable task_management
sudo systemctl start task_management
```

#### Step 8: Configure Nginx
```bash
sudo nano /etc/nginx/sites-available/task_management
```

Add:
```nginx
upstream task_app {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name your_domain.com;

    client_max_body_size 20M;

    location / {
        proxy_pass http://task_app;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }

    location /static {
        alias /var/www/task_management/app/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/task_management /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### Step 9: SSL Certificate (Let's Encrypt)
```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d your_domain.com
```

#### Step 10: Firewall Rules
```bash
sudo ufw enable
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

---

### Option 2: Docker Deployment

#### Step 1: Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy application
COPY . .

# Expose port
EXPOSE 5000

# Run application
CMD ["gunicorn", "--workers", "4", "--worker-class", "eventlet", "--bind", "0.0.0.0:5000", "run:app"]
```

#### Step 2: Create docker-compose.yml
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: task_management
      POSTGRES_USER: task_user
      POSTGRES_PASSWORD: strong_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      FLASK_ENV: production
      DATABASE_URL: postgresql://task_user:strong_password@db:5432/task_management
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      - db
    volumes:
      - ./app:/app/app

volumes:
  postgres_data:
```

#### Step 3: Deploy with Docker
```bash
docker-compose up -d
```

---

### Option 3: Heroku Deployment

#### Step 1: Create Procfile
```
web: gunicorn --worker-class eventlet -w 1 run:app
release: python manage.py init-db
```

#### Step 2: Create runtime.txt
```
python-3.11.7
```

#### Step 3: Login to Heroku
```bash
heroku login
heroku create your-app-name
```

#### Step 4: Add PostgreSQL
```bash
heroku addons:create heroku-postgresql:hobby-dev
```

#### Step 5: Set Environment Variables
```bash
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_hex(32))")
```

#### Step 6: Deploy
```bash
git push heroku main
```

---

## Monitoring & Maintenance

### View Logs
```bash
# Systemd logs
sudo journalctl -u task_management -n 50 -f

# Application logs
tail -f /var/log/task_management/error.log
```

### Database Backup
```bash
# Backup
pg_dump task_management > backup.sql

# Restore
psql task_management < backup.sql
```

### Database Maintenance
```bash
# Vacuum
vacuumdb task_management

# Analyze
analyzedb task_management
```

### Monitor Disk Space
```bash
df -h
du -sh /var/www/task_management
```

---

## Performance Optimization

### Database Optimization
```sql
-- Analyze table
ANALYZE tasks;
ANALYZE users;

-- Reindex
REINDEX TABLE tasks;
REINDEX TABLE users;
```

### Web Server Optimization
- Enable gzip compression
- Set caching headers
- Use CDN for static files
- Enable HTTP/2

### Application Optimization
- Use connection pooling
- Cache database queries
- Optimize API responses
- Implement rate limiting

---

## Security Checklist

- [ ] Change default SECRET_KEY
- [ ] Update PostgreSQL password
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall
- [ ] Set up SSH keys
- [ ] Regular backups
- [ ] Monitor error logs
- [ ] Update dependencies regularly
- [ ] Enable CSRF protection
- [ ] Validate all user input

---

## Troubleshooting

### Application won't start
```bash
sudo systemctl status task_management
sudo journalctl -u task_management -n 50
```

### Database connection issues
```bash
# Test connection
psql -h localhost -U task_user -d task_management

# Check password
sudo -u postgres psql
ALTER USER task_user WITH PASSWORD 'new_password';
```

### High CPU usage
- Check for slow queries
- Review application logs
- Monitor database performance

### Out of disk space
- Check database size
- Clean up old logs
- Archive old backups

---

## Rollback Procedure

If deployment fails:
```bash
# Stop application
sudo systemctl stop task_management

# Restore previous version
cd /var/www/task_management
git checkout previous_commit
git pull

# Restart
sudo systemctl start task_management
```

---

## Support

For deployment issues, check:
1. Application logs
2. PostgreSQL logs
3. Nginx/web server logs
4. System logs

Common issues documentation: [See README.md](README.md#troubleshooting)
