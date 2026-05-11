#!/usr/bin/env python
"""
Smart Task Management System
Main entry point for the application
"""
import os
from app import create_app, socketio
from config import config

if __name__ == '__main__':
    # Get configuration from environment or use default
    env = os.getenv('FLASK_ENV', 'development')
    app = create_app(env)
    
    # Run the application with SocketIO support
    socketio.run(
        app,
        host='0.0.0.0',
        port=5000,
        debug=(env == 'development')
    )
