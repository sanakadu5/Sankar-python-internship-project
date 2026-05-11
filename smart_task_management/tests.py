"""Tests for the Smart Task Management System"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app import create_app, db
from app.models import User, Task

class TaskManagementTestCase(unittest.TestCase):
    """Base test case for task management system"""
    
    def setUp(self):
        """Set up test app and database"""
        self.app = create_app('testing')
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            # Create test user
            self.user = User(username='testuser', email='test@example.com')
            self.user.set_password('password123')
            db.session.add(self.user)
            db.session.commit()
    
    def tearDown(self):
        """Clean up after tests"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_user_registration(self):
        """Test user registration"""
        response = self.client.post('/auth/register', data={
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'password123',
            'confirm_password': 'password123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        
        with self.app.app_context():
            user = User.query.filter_by(username='newuser').first()
            self.assertIsNotNone(user)
    
    def test_user_login(self):
        """Test user login"""
        response = self.client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'password123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
    
    def test_task_creation(self):
        """Test creating a task via API"""
        # Login first
        self.client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'password123'
        })
        
        # Create task
        response = self.client.post('/api/tasks', json={
            'title': 'Test Task',
            'description': 'Test Description',
            'priority': 'high'
        })
        
        self.assertEqual(response.status_code, 201)
        
        with self.app.app_context():
            task = Task.query.first()
            self.assertIsNotNone(task)
            self.assertEqual(task.title, 'Test Task')
    
    def test_get_tasks(self):
        """Test getting all tasks"""
        # Login
        self.client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'password123'
        })
        
        # Create task
        with self.app.app_context():
            task = Task(
                user_id=self.user.id,
                title='Test Task',
                description='Test'
            )
            db.session.add(task)
            db.session.commit()
        
        # Get tasks
        response = self.client.get('/api/tasks')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data['tasks']), 1)
    
    def test_task_update(self):
        """Test updating a task"""
        # Login
        self.client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'password123'
        })
        
        # Create task
        with self.app.app_context():
            task = Task(
                user_id=self.user.id,
                title='Test Task',
                status='pending'
            )
            db.session.add(task)
            db.session.commit()
            task_id = task.id
        
        # Update task
        response = self.client.put(f'/api/tasks/{task_id}', json={
            'status': 'completed'
        })
        
        self.assertEqual(response.status_code, 200)
    
    def test_task_deletion(self):
        """Test deleting a task"""
        # Login
        self.client.post('/auth/login', data={
            'username': 'testuser',
            'password': 'password123'
        })
        
        # Create task
        with self.app.app_context():
            task = Task(
                user_id=self.user.id,
                title='Test Task'
            )
            db.session.add(task)
            db.session.commit()
            task_id = task.id
        
        # Delete task
        response = self.client.delete(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        
        # Verify deletion
        response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
