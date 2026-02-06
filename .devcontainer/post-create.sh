#!/bin/bash
# Post-create setup for Codespaces

echo "🚀 Setting up Chemical Equipment Visualizer..."

# Backend setup
echo "📦 Setting up Django backend..."
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
echo "✅ Backend ready"

# Frontend setup
echo "📦 Setting up React frontend..."
cd ../frontend-web
npm install
echo "✅ Frontend ready"

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To run the project:"
echo "  Backend:  cd backend && source venv/bin/activate && python manage.py runserver 0.0.0.0:8000"
echo "  Frontend: cd frontend-web && npm start"
echo ""
