#!/usr/bin/env python
"""
Management script for the Chemical Equipment Visualizer project
Helps with common tasks like initialization, cleanup, and testing
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path


def run_command(cmd, cwd=None, description=""):
    """Run a shell command"""
    print(f"\n{'='*60}")
    if description:
        print(f"📌 {description}")
    print(f"{'='*60}")
    print(f"Running: {' '.join(cmd)}")
    print()
    
    try:
        result = subprocess.run(cmd, cwd=cwd, shell=True, check=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"❌ Command failed with error code {e.returncode}")
        return False


class ProjectManager:
    def __init__(self):
        self.root_dir = Path(__file__).parent
        self.backend_dir = self.root_dir / 'backend'
        self.frontend_web_dir = self.root_dir / 'frontend-web'
        self.frontend_desktop_dir = self.root_dir / 'frontend-desktop'

    def init_backend(self):
        """Initialize Django backend"""
        print("\n🔧 Initializing Django Backend...")
        
        # Activate venv and migrate
        if not self.backend_dir.joinpath('venv').exists():
            run_command(
                f'python -m venv venv',
                cwd=self.backend_dir,
                description="Creating virtual environment"
            )
        
        run_command(
            'python manage.py migrate',
            cwd=self.backend_dir,
            description="Running migrations"
        )
        
        print("\n✅ Backend initialized!")

    def init_frontend_web(self):
        """Initialize React frontend"""
        print("\n🔧 Initializing React Frontend...")
        
        run_command(
            'npm install',
            cwd=self.frontend_web_dir,
            description="Installing npm dependencies"
        )
        
        print("\n✅ Frontend initialized!")

    def init_frontend_desktop(self):
        """Initialize PyQt5 desktop frontend"""
        print("\n🔧 Initializing PyQt5 Desktop Frontend...")
        
        if not self.frontend_desktop_dir.joinpath('venv').exists():
            run_command(
                f'python -m venv venv',
                cwd=self.frontend_desktop_dir,
                description="Creating virtual environment"
            )
        
        print("\n✅ Desktop frontend initialized!")

    def init_all(self):
        """Initialize entire project"""
        print("\n" + "="*60)
        print("🚀 INITIALIZING ENTIRE PROJECT")
        print("="*60)
        
        self.init_backend()
        self.init_frontend_web()
        self.init_frontend_desktop()
        
        print("\n" + "="*60)
        print("✅ PROJECT INITIALIZATION COMPLETE!")
        print("="*60)

    def clean_backend(self):
        """Clean backend cache and database"""
        print("\n🧹 Cleaning Backend...")
        
        # Remove pycache
        for root, dirs, files in os.walk(self.backend_dir):
            if '__pycache__' in dirs:
                import shutil
                shutil.rmtree(os.path.join(root, '__pycache__'))
        
        # Remove database
        db_file = self.backend_dir / 'db.sqlite3'
        if db_file.exists():
            os.remove(db_file)
            print("🗑️  Removed database")
        
        print("✅ Backend cleaned!")

    def clean_frontend(self):
        """Clean frontend artifacts"""
        print("\n🧹 Cleaning Frontend...")
        
        import shutil
        
        # Remove node_modules
        node_modules = self.frontend_web_dir / 'node_modules'
        if node_modules.exists():
            shutil.rmtree(node_modules)
            print("🗑️  Removed node_modules")
        
        # Remove build
        build_dir = self.frontend_web_dir / 'build'
        if build_dir.exists():
            shutil.rmtree(build_dir)
            print("🗑️  Removed build directory")
        
        print("✅ Frontend cleaned!")

    def clean_all(self):
        """Clean entire project"""
        print("\n" + "="*60)
        print("🧹 CLEANING PROJECT")
        print("="*60)
        
        self.clean_backend()
        self.clean_frontend()
        
        print("\n✅ Project cleaned!")

    def run_backend(self):
        """Run Django backend server"""
        print("\n🚀 Starting Backend Server...")
        run_command(
            'python manage.py runserver',
            cwd=self.backend_dir,
            description="Running Django development server"
        )

    def run_frontend(self):
        """Run React frontend"""
        print("\n🚀 Starting Frontend...")
        run_command(
            'npm start',
            cwd=self.frontend_web_dir,
            description="Running React development server"
        )

    def run_desktop(self):
        """Run PyQt5 desktop app"""
        print("\n🚀 Starting Desktop App...")
        run_command(
            'python main.py',
            cwd=self.frontend_desktop_dir,
            description="Running PyQt5 application"
        )

    def test_api(self):
        """Test API endpoints"""
        print("\n🧪 Testing API Endpoints...")
        
        try:
            import requests
            
            base_url = 'http://localhost:8000/api'
            
            print("\n📝 Testing datasets list endpoint...")
            response = requests.get(f'{base_url}/datasets/')
            print(f"Status: {response.status_code}")
            
            print("\n📝 Testing equipment list endpoint...")
            response = requests.get(f'{base_url}/equipment/')
            print(f"Status: {response.status_code}")
            
            print("\n✅ API is responding!")
        except Exception as e:
            print(f"❌ API test failed: {e}")
            print("Make sure the backend server is running")

    def create_sample_data(self):
        """Create sample data by uploading CSV"""
        print("\n📊 Creating sample data...")
        
        try:
            import requests
            
            csv_file = self.root_dir / 'sample_equipment_data.csv'
            
            if not csv_file.exists():
                print(f"❌ Sample CSV not found at {csv_file}")
                return
            
            with open(csv_file, 'rb') as f:
                files = {'file': f}
                data = {'name': 'Sample Equipment Data'}
                
                response = requests.post(
                    'http://localhost:8000/api/datasets/upload_csv/',
                    files=files,
                    data=data
                )
                
                if response.status_code == 201:
                    print("✅ Sample data uploaded successfully!")
                else:
                    print(f"❌ Upload failed: {response.text}")
        except Exception as e:
            print(f"❌ Failed to upload sample data: {e}")
            print("Make sure the backend server is running")

    def show_status(self):
        """Show project status"""
        print("\n" + "="*60)
        print("📊 PROJECT STATUS")
        print("="*60)
        
        print(f"\nRoot Directory: {self.root_dir}")
        
        print("\n📁 Directories:")
        for name, path in [
            ("Backend", self.backend_dir),
            ("Web Frontend", self.frontend_web_dir),
            ("Desktop Frontend", self.frontend_desktop_dir),
        ]:
            exists = "✅" if path.exists() else "❌"
            print(f"  {exists} {name}: {path}")
        
        print("\n📦 Dependencies:")
        
        # Check Python
        try:
            result = subprocess.run(['python', '--version'], capture_output=True, text=True)
            print(f"  ✅ Python: {result.stdout.strip()}")
        except:
            print("  ❌ Python not found")
        
        # Check Node
        try:
            result = subprocess.run(['node', '--version'], capture_output=True, text=True)
            print(f"  ✅ Node: {result.stdout.strip()}")
        except:
            print("  ❌ Node not found")
        
        # Check npm
        try:
            result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
            print(f"  ✅ npm: {result.stdout.strip()}")
        except:
            print("  ❌ npm not found")


def main():
    parser = argparse.ArgumentParser(
        description='Chemical Equipment Visualizer Project Manager'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    subparsers.add_parser('init', help='Initialize entire project')
    subparsers.add_parser('init-backend', help='Initialize backend only')
    subparsers.add_parser('init-frontend', help='Initialize frontend only')
    subparsers.add_parser('init-desktop', help='Initialize desktop frontend only')
    
    subparsers.add_parser('clean', help='Clean entire project')
    subparsers.add_parser('clean-backend', help='Clean backend only')
    subparsers.add_parser('clean-frontend', help='Clean frontend only')
    
    subparsers.add_parser('run-backend', help='Run backend server')
    subparsers.add_parser('run-frontend', help='Run web frontend')
    subparsers.add_parser('run-desktop', help='Run desktop app')
    
    subparsers.add_parser('test-api', help='Test API endpoints')
    subparsers.add_parser('sample-data', help='Upload sample data')
    
    subparsers.add_parser('status', help='Show project status')
    
    args = parser.parse_args()
    
    manager = ProjectManager()
    
    commands = {
        'init': manager.init_all,
        'init-backend': manager.init_backend,
        'init-frontend': manager.init_frontend_web,
        'init-desktop': manager.init_frontend_desktop,
        'clean': manager.clean_all,
        'clean-backend': manager.clean_backend,
        'clean-frontend': manager.clean_frontend,
        'run-backend': manager.run_backend,
        'run-frontend': manager.run_frontend,
        'run-desktop': manager.run_desktop,
        'test-api': manager.test_api,
        'sample-data': manager.create_sample_data,
        'status': manager.show_status,
    }
    
    if args.command in commands:
        commands[args.command]()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
