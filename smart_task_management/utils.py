# Development and testing utilities

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

def create_test_app():
    """Create an app for testing"""
    os.environ['FLASK_ENV'] = 'testing'
    from app import create_app
    return create_app('testing')

def run_tests():
    """Run unit tests"""
    import pytest
    pytest.main(['-v', 'tests/'])

def lint_code():
    """Run linting on codebase"""
    import subprocess
    subprocess.run(['pylint', 'app/', 'run.py', 'config.py'])

if __name__ == '__main__':
    print("Available utilities:")
    print("- create_test_app()")
    print("- run_tests()")
    print("- lint_code()")
