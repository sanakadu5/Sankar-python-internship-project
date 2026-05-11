#!/usr/bin/env python
"""
CLI utility for database management
"""
import os
import click
from app import create_app, db
from app.models import User, Task

app = create_app(os.getenv('FLASK_ENV', 'development'))

@click.group()
def cli():
    """Database management commands"""
    pass

@cli.command()
def init_db():
    """Initialize the database"""
    with app.app_context():
        db.create_all()
        click.echo("✓ Database initialized successfully!")

@cli.command()
def drop_db():
    """Drop all database tables"""
    if click.confirm('Are you sure you want to drop all tables?'):
        with app.app_context():
            db.drop_all()
            click.echo("✓ All database tables dropped!")

@cli.command()
def seed_db():
    """Seed database with sample data"""
    with app.app_context():
        # Check if data exists
        if User.query.first():
            click.echo("Database already has data. Skipping seed.")
            return
        
        # Create sample user
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        click.echo(f"✓ Created test user: testuser / password123")
        
        # Create sample tasks
        tasks_data = [
            {
                'title': 'Complete project documentation',
                'description': 'Write comprehensive documentation for the task management system',
                'priority': 'high',
                'status': 'pending'
            },
            {
                'title': 'Setup PostgreSQL database',
                'description': 'Configure and initialize PostgreSQL database',
                'priority': 'critical',
                'status': 'in_progress'
            },
            {
                'title': 'Create user interface',
                'description': 'Design and develop responsive UI',
                'priority': 'high',
                'status': 'in_progress'
            },
            {
                'title': 'Implement WebSocket features',
                'description': 'Add real-time task updates',
                'priority': 'medium',
                'status': 'pending'
            },
            {
                'title': 'Write unit tests',
                'description': 'Create comprehensive unit tests',
                'priority': 'medium',
                'status': 'pending'
            }
        ]
        
        for task_data in tasks_data:
            task = Task(user_id=user.id, **task_data)
            db.session.add(task)
        
        db.session.commit()
        click.echo(f"✓ Created {len(tasks_data)} sample tasks")

@cli.command()
@click.option('--username', prompt='Username', help='Username for new admin')
@click.option('--email', prompt='Email', help='Email address')
@click.option('--password', prompt=True, hide_input=True, confirmation_prompt=True, help='Password')
def create_admin(username, email, password):
    """Create a new admin user"""
    with app.app_context():
        if User.query.filter_by(username=username).first():
            click.echo("✗ User already exists!")
            return
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo(f"✓ Admin user '{username}' created successfully!")

if __name__ == '__main__':
    cli()
