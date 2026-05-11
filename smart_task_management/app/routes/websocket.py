from flask import request
from flask_login import current_user
from app import socketio

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    if current_user.is_authenticated:
        room = f'user_{current_user.id}'
        socketio.join_room(room)
        socketio.emit('status', {'data': f'Connected to real-time updates (Room: {room})'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    if current_user.is_authenticated:
        print(f'User {current_user.username} disconnected')

@socketio.on('join')
def on_join(data):
    """User joins their room"""
    if current_user.is_authenticated:
        room = f'user_{current_user.id}'
        socketio.join_room(room)
        socketio.emit('status', {
            'data': f'{current_user.username} has joined the room.',
            'room': room
        })

@socketio.on('leave')
def on_leave(data):
    """User leaves their room"""
    if current_user.is_authenticated:
        room = f'user_{current_user.id}'
        socketio.leave_room(room)
        socketio.emit('status', {
            'data': f'{current_user.username} has left the room.'
        })
