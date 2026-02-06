# Quick Start Guide

This guide will help you get the Chemical Equipment Parameter Visualizer running in minutes.

## Prerequisites

- **Python 3.8+** - Download from https://www.python.org
- **Node.js 14+** - Download from https://nodejs.org
- **Git** - Download from https://git-scm.com

## 5-Minute Setup

### Step 1: Backend Setup (2 minutes)

```bash
cd backend

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Backend will run at: `http://localhost:8000`

### Step 2: Web Frontend Setup (2 minutes)

Open a new terminal:

```bash
cd frontend-web
npm install
npm start
```

Web app will open at: `http://localhost:3000`

### Step 3: Desktop Frontend Setup (1 minute)

Open another terminal:

```bash
cd frontend-desktop

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

## Test the Application

1. **Web App Test:**
   - Open http://localhost:3000
   - Drag & drop `sample_equipment_data.csv` file into the upload area
   - See data table, charts, and statistics

2. **Desktop App Test:**
   - Click "📁 Upload CSV" button
   - Select `sample_equipment_data.csv`
   - View all tabs (Statistics, Charts, Data Table)

3. **API Test:**
   ```bash
   curl http://localhost:8000/api/datasets/
   ```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Make sure virtual environment is activated and requirements installed |
| `npm ERR!` | Delete `node_modules` folder and run `npm install` again |
| `Connection refused` on localhost:8000 | Backend server not running - check terminal |
| `localhost:3000 not responding` | Frontend not started - check terminal |
| CORS errors | Make sure Django backend is running |

## What's Included?

✅ Django REST API with database
✅ React web application with charts
✅ PyQt5 desktop application
✅ Sample CSV data for testing
✅ Complete documentation
✅ Git/GitHub setup guide

## Next Steps

1. Read [README.md](README.md) for detailed documentation
2. Check [API endpoints](README.md#api-endpoints) for integration
3. Explore the code in each directory
4. Customize for your needs
5. Push to GitHub using [GITHUB_SETUP.md](GITHUB_SETUP.md)

## File Structure

```
ChemEquipmentVisualizer/
├── backend/                 # Django REST API
├── frontend-web/            # React web app
├── frontend-desktop/        # PyQt5 desktop app
├── sample_equipment_data.csv # Test data
├── README.md                # Full documentation
├── QUICKSTART.md           # This file
└── GITHUB_SETUP.md         # GitHub guide
```

## Support

For detailed information, refer to:
- Backend setup: [backend/README.md](backend/) (or create one)
- Frontend setup: [frontend-web/README.md](frontend-web/) (or create one)
- Desktop setup: [frontend-desktop/README.md](frontend-desktop/) (or create one)

---

**Ready to go!** You now have a fully functional hybrid web + desktop application for chemical equipment visualization. 🚀
