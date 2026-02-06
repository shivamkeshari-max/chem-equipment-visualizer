# Chemical Equipment Visualizer

Hybrid web + desktop application to visualize chemical equipment parameters.

See project folders: `backend/`, `frontend-web/`, `frontend-desktop/`.

Run instructions are in QUICKSTART.md and README.md in the project root.
# Chemical Equipment Parameter Visualizer

A hybrid web + desktop application for visualizing and analyzing chemical equipment parameters.

## Project Structure

```
ChemEquipmentVisualizer/
├── backend/                    # Django REST API backend
│   ├── equipment_api/          # Django project settings
│   ├── equipment/              # Django app with models & views
│   ├── manage.py               # Django management script
│   ├── db.sqlite3              # SQLite database
│   └── requirements.txt
├── frontend-web/               # React web application
│   ├── public/
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── frontend-desktop/           # PyQt5 desktop application
│   ├── main.py                 # Desktop app entry point
│   └── requirements.txt
├── sample_equipment_data.csv   # Sample CSV for testing
└── README.md
```

## Features

### Backend (Django)
- **CSV Upload**: Upload equipment data from CSV files
- **Data Parsing**: Automatic parsing and validation of CSV data
- **Statistics**: Calculation of summary statistics and analytics
- **API Endpoints**: RESTful API for data access
- **Database**: SQLite database storing last 5 uploaded datasets
- **CORS Support**: Cross-Origin Resource Sharing enabled

### Frontend - Web (React)
- **Data Upload**: Drag-and-drop CSV file upload
- **Data Table**: Sortable table with equipment details
- **Charts**: Multiple chart types (Line, Bar, Pie)
  - Flowrate trend
  - Pressure distribution
  - Temperature distribution
  - Equipment type distribution
- **Statistics Panel**: Summary statistics and key metrics
- **Dataset Management**: Switch between uploaded datasets

### Frontend - Desktop (PyQt5)
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Same Visualization**: Identical charts and data display as web version
- **Direct API Integration**: Connects to Django backend
- **File Upload**: Built-in file selection and upload
- **Tabbed Interface**: Statistics, Charts, and Data Table tabs

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Backend | Python Django + DRF | API and data processing |
| Data Processing | Pandas | CSV parsing and analytics |
| Database | SQLite | Persistent storage |
| Web Frontend | React.js + Chart.js | Web UI visualization |
| Desktop Frontend | PyQt5 + Matplotlib | Desktop UI visualization |
| Version Control | Git & GitHub | Code management |

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 14+ (for React)
- pip (Python package manager)
- npm or yarn (Node package manager)

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize database:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

6. Run the backend server:
```bash
python manage.py runserver
```

The backend will be available at `http://localhost:8000/api/`

### Web Frontend Setup

1. Navigate to frontend-web directory:
```bash
cd frontend-web
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The web app will open at `http://localhost:3000`

### Desktop Frontend Setup

1. Navigate to frontend-desktop directory:
```bash
cd frontend-desktop
```

2. Create a virtual environment:
```bash
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the desktop application:
```bash
python main.py
```

## CSV File Format

The uploaded CSV file should contain the following columns:

| Column | Type | Description |
|--------|------|-------------|
| Equipment Name | String | Unique identifier for the equipment |
| Type | String | Type of equipment (e.g., Centrifugal Pump, Heat Exchanger) |
| Flowrate | Float | Flow rate in units/min |
| Pressure | Float | Pressure in bar/psi |
| Temperature | Float | Temperature in °C/°F |

### Sample CSV:
```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump A-101,Centrifugal Pump,250.5,15.2,45.3
Heat Exchanger HX-201,Shell & Tube,500.2,12.3,65.2
```

## API Endpoints

### Datasets
- **POST** `/api/datasets/upload_csv/` - Upload and parse CSV file
- **GET** `/api/datasets/` - List all datasets
- **GET** `/api/datasets/{id}/` - Get dataset details
- **GET** `/api/datasets/latest/` - Get most recent dataset
- **GET** `/api/datasets/{id}/statistics/` - Get dataset statistics
- **GET** `/api/datasets/list_all/` - List all stored datasets (max 5)

### Equipment
- **GET** `/api/equipment/` - List all equipment
- **GET** `/api/equipment/?dataset_id={id}` - Filter by dataset
- **GET** `/api/equipment/{id}/` - Get equipment details

## Usage Examples

### Upload via Web App
1. Open the web app (http://localhost:3000)
2. Click the file upload area or drag-and-drop a CSV file
3. View statistics, charts, and data table automatically

### Upload via Desktop App
1. Run the desktop application
2. Click "📁 Upload CSV" button
3. Select your CSV file
4. View all visualizations in tabs

### API Usage with curl
```bash
# Upload CSV file
curl -X POST \
  -F "file=@sample_equipment_data.csv" \
  -F "name=Sample Data" \
  http://localhost:8000/api/datasets/upload_csv/

# Get latest dataset
curl http://localhost:8000/api/datasets/latest/

# Get statistics
curl http://localhost:8000/api/datasets/1/statistics/

# List all equipment
curl http://localhost:8000/api/equipment/
```

## Database Models

### EquipmentDataset
Stores information about uploaded CSV files
- `name`: Dataset name
- `uploaded_at`: Timestamp of upload
- `file`: CSV file reference

### Equipment
Stores individual equipment entries
- `name`: Equipment name
- `equipment_type`: Type of equipment
- `flowrate`: Flow rate value
- `pressure`: Pressure value
- `temperature`: Temperature value
- `dataset`: Foreign key to EquipmentDataset

### DatasetSummary
Stores calculated statistics for each dataset
- `total_equipment`: Count of equipment
- `avg_flowrate`, `avg_pressure`, `avg_temperature`: Average values
- `equipment_types`: JSON map of type distribution

## Data Retention

The application automatically maintains a maximum of 5 most recent datasets:
- When a new dataset is uploaded, old datasets beyond the 5 most recent are automatically deleted
- This keeps the database size manageable

## Performance Considerations

- **File Upload**: Handles CSV files with hundreds of equipment entries
- **Charts**: Efficient rendering with Chart.js (web) and Matplotlib (desktop)
- **API Response**: Average response time < 100ms for standard datasets
- **Database**: SQLite suitable for up to thousands of equipment records

## Development Tips

### Running All Services

Terminal 1 - Backend:
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python manage.py runserver
```

Terminal 2 - Web Frontend:
```bash
cd frontend-web
npm start
```

Terminal 3 - Desktop Frontend:
```bash
cd frontend-desktop
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

### Troubleshooting

**CORS Error**: Make sure the Django backend is running and CORS_ALLOWED_ORIGINS includes your frontend URL

**Database Issues**: Delete `db.sqlite3` and run migrations again
```bash
python manage.py migrate
```

**Module Not Found**: Ensure you're in the correct virtual environment and all dependencies are installed

## Admin Dashboard

Access Django admin at `http://localhost:8000/admin` (requires superuser account)
- View and manage datasets
- Browse equipment entries
- Check dataset statistics

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Commit with clear messages
5. Push and create a pull request

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions, please create an issue in the GitHub repository.
