#!/usr/bin/env python
"""
Quick setup script for Smart Task Management System
Automates the initial setup process
"""
import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, description):
    """Run a command and report status"""
    print(f"\n{'='*60}")
    print(f"▶ {description}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(cmd, shell=True, check=True)
        print(f"✓ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {description} failed!")
        print(f"Error details: {e}")
        return False

def create_env_file():
    """Create .env file with user input"""
    print("\n" + "="*60)
    print("▶ Configure Environment Variables")
    print("="*60)
    
    if os.path.exists('.env'):
        response = input("❓ .env file already exists. Overwrite? (y/n): ").lower()
        if response != 'y':
            print("⊘ Skipping .env creation")
            return True
    
    print("\nEnter your configuration:")
    print("(Press Enter to use default values)\n")
    
    db_user = input("PostgreSQL username [postgres]: ").strip() or "postgres"
    db_password = input("PostgreSQL password [password]: ").strip() or "password"
    db_host = input("PostgreSQL host [localhost]: ").strip() or "localhost"
    db_port = input("PostgreSQL port [5432]: ").strip() or "5432"
    db_name = input("Database name [task_management]: ").strip() or "task_management"
    
    # Generate secret key
    import secrets
    secret_key = secrets.token_hex(32)
    
    env_content = f"""FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY={secret_key}
DATABASE_URL=postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✓ .env file created successfully!")
    print(f"  Database: {db_name}")
    print(f"  Host: {db_host}:{db_port}")
    return True

def main():
    """Main setup function"""
    print("\n")
    print("╔" + "═"*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "  Smart Task Management System - Setup Script".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "═"*58 + "╝")
    
    steps = [
        ("Creating virtual environment", 
         "python -m venv venv" if sys.platform != "win32" else "python -m venv venv"),
        ("Activating virtual environment",
         "source venv/bin/activate" if sys.platform != "win32" else "venv\\Scripts\\activate"),
    ]
    
    print("\n" + "="*60)
    print("STEP 1: Virtual Environment Setup")
    print("="*60)
    
    if not os.path.exists('venv'):
        if not run_command("python -m venv venv", "Creating virtual environment"):
            print("✗ Setup failed at virtual environment creation")
            return False
        print("\n⚠ Virtual environment created.")
        print("⚠ Please activate it manually:")
        if sys.platform == "win32":
            print("  - Windows: .\\venv\\Scripts\\activate")
        else:
            print("  - macOS/Linux: source venv/bin/activate")
        print("\nThen run this script again.\n")
        return False
    else:
        print("✓ Virtual environment already exists")
    
    print("\n" + "="*60)
    print("STEP 2: Installing Dependencies")
    print("="*60)
    
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        return False
    
    print("\n" + "="*60)
    print("STEP 3: Environment Configuration")
    print("="*60)
    
    if not create_env_file():
        return False
    
    print("\n" + "="*60)
    print("STEP 4: Database Setup")
    print("="*60)
    
    response = input("\n❓ Initialize database with sample data? (y/n): ").lower()
    if response == 'y':
        print("\nInitializing database...")
        if not run_command("python manage.py init-db", "Initializing database"):
            print("⚠ Database initialization failed. You may need to setup PostgreSQL first.")
        
        response2 = input("\n❓ Seed database with sample data? (y/n): ").lower()
        if response2 == 'y':
            if not run_command("python manage.py seed-db", "Seeding database"):
                print("⚠ Database seeding failed.")
    
    print("\n" + "="*60)
    print("✓ SETUP COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("1. Make sure PostgreSQL is running")
    print("2. Verify your .env configuration")
    print("3. Run: python run.py")
    print("4. Visit: http://localhost:5000")
    print("\nFor detailed setup instructions, see SETUP.md")
    print("")
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n✗ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)
