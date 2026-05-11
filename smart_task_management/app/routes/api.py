from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db, socketio
from app.models import Task
from datetime import datetime

api_bp = Blueprint('api', __name__)

# Add Task
@api_bp.route('/tasks', methods=['POST'])
@login_required
def add_task():
    """Add a new task"""
    try:
        data = request.get_json()
        
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        task = Task(
            user_id=current_user.id,
            title=data.get('title'),
            description=data.get('description', ''),
            priority=data.get('priority', 'medium'),
            status=data.get('status', 'pending'),
            due_date=datetime.fromisoformat(data['due_date']) if data.get('due_date') else None
        )
        
        db.session.add(task)
        db.session.commit()
        
        # Emit WebSocket event to specific user room
        socketio.emit('task_added', {'task': task.to_dict()}, to=f'user_{current_user.id}', skip_sid=False)
        
        return jsonify({
            'success': True,
            'message': 'Task added successfully',
            'task': task.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get All Tasks
@api_bp.route('/tasks', methods=['GET'])
@login_required
def get_tasks():
    """Get all tasks for current user"""
    try:
        tasks = Task.query.filter_by(user_id=current_user.id).all()
        return jsonify({
            'success': True,
            'tasks': [task.to_dict() for task in tasks]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get Task by ID
@api_bp.route('/tasks/<int:task_id>', methods=['GET'])
@login_required
def get_task(task_id):
    """Get a specific task"""
    try:
        task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({
            'success': True,
            'task': task.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update Task
@api_bp.route('/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    """Update a task"""
    try:
        task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        data = request.get_json()
        
        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'priority' in data:
            task.priority = data['priority']
        if 'status' in data:
            task.status = data['status']
        if 'due_date' in data:
            task.due_date = datetime.fromisoformat(data['due_date']) if data['due_date'] else None
        
        task.updated_at = datetime.utcnow()
        db.session.commit()
        
        # Emit WebSocket event
        socketio.emit('task_updated', {'task': task.to_dict()}, room=f'user_{current_user.id}')
        
        return jsonify({
            'success': True,
            'message': 'Task updated successfully',
            'task': task.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete Task
@api_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    """Delete a task"""
    try:
        task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        db.session.delete(task)
        db.session.commit()
        
        # Emit WebSocket event
        socketio.emit('task_deleted', {'task_id': task_id}, room=f'user_{current_user.id}')
        
        return jsonify({
            'success': True,
            'message': 'Task deleted successfully'
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get Analytics
@api_bp.route('/analytics', methods=['GET'])
@login_required
def get_analytics():
    """Get analytics data"""
    try:
        import pandas as pd
        import numpy as np
        
        tasks = Task.query.filter_by(user_id=current_user.id).all()
        
        if not tasks:
            return jsonify({
                'success': True,
                'total_tasks': 0,
                'completed_tasks': 0,
                'pending_tasks': 0,
                'in_progress_tasks': 0,
                'completion_percentage': 0,
                'task_by_priority': {},
                'task_by_status': {}
            }), 200
        
        # Convert to DataFrame
        data = [task.to_dict() for task in tasks]
        df = pd.DataFrame(data)
        
        # Calculate metrics
        total_tasks = len(df)
        completed_tasks = len(df[df['status'] == 'completed'])
        pending_tasks = len(df[df['status'] == 'pending'])
        in_progress_tasks = len(df[df['status'] == 'in_progress'])
        completion_percentage = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        # Count by priority
        priority_counts = df['priority'].value_counts().to_dict()
        
        # Count by status
        status_counts = df['status'].value_counts().to_dict()
        
        # Average completion time (for completed tasks)
        completed_df = df[df['status'] == 'completed']
        
        return jsonify({
            'success': True,
            'total_tasks': int(total_tasks),
            'completed_tasks': int(completed_tasks),
            'pending_tasks': int(pending_tasks),
            'in_progress_tasks': int(in_progress_tasks),
            'completion_percentage': round(completion_percentage, 2),
            'task_by_priority': {k: int(v) for k, v in priority_counts.items()},
            'task_by_status': {k: int(v) for k, v in status_counts.items()}
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
