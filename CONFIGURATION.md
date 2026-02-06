# Project Configuration Files

## Backend Configuration

### Django Settings (equipment_api/settings.py)

Key configurations:
- **DEBUG** = True (development) - Set to False for production
- **ALLOWED_HOSTS** = ['*'] - Restrict to specific hosts in production
- **DATABASES** = SQLite (db.sqlite3) - Can switch to PostgreSQL/MySQL
- **INSTALLED_APPS** = Django apps including REST framework and CORS
- **CORS_ALLOWED_ORIGINS** = Localhost ports for development

### Environment Variables

Create a `.env` file in backend directory:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

Then update settings.py to use python-dotenv:

```python
from decouple import config

SECRET_KEY = config('SECRET_KEY', default='insecure-dev-key')
DEBUG = config('DEBUG', default=True, cast=bool)
```

## Frontend Configuration

### React App (.env)

Create `.env` in frontend-web directory:

```
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_TITLE=Chemical Equipment Visualizer
```

### Web App Build Configuration

```bash
# Development
npm start

# Production build
npm run build

# Test
npm test
```

## Desktop Application Configuration

The desktop app uses environment variables for API connection:

```python
# Edit in frontend-desktop/main.py
API_BASE_URL = 'http://localhost:8000/api'
```

Or create `.env`:

```
API_URL=http://localhost:8000/api
```

## Database Configuration

### SQLite (Default - Development)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### PostgreSQL (Production)

```python
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default='postgresql://user:password@localhost:5432/chem_equipment',
        conn_max_age=600
    )
}
```

Install: `pip install dj-database-url psycopg2-binary`

### MySQL

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'chem_equipment',
        'USER': 'root',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Install: `pip install mysqlclient`

## Static Files & Media

### For Development

Files are served directly by Django with `DEBUG=True`.

### For Production

```bash
# Collect static files
python manage.py collectstatic --noinput

# Configure web server (Nginx/Apache) to serve:
# /static/    -> STATIC_ROOT
# /media/     -> MEDIA_ROOT
```

## API Configuration

### Pagination

```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 100,  # Adjust as needed
}
```

### Authentication (Optional)

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

## CORS Configuration

### Development

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:8000",
]
```

### Production

```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com",
    "https://api.yourdomain.com",
]

CORS_ALLOW_CREDENTIALS = True
```

## Logging Configuration

Add to settings.py:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'error.log',
        },
    },
    'root': {
        'handlers': ['file'],
        'level': 'ERROR',
    },
}
```

## Deployment Checklist

- [ ] Set `DEBUG = False`
- [ ] Update `ALLOWED_HOSTS` to production domain
- [ ] Use strong `SECRET_KEY`
- [ ] Configure proper database (PostgreSQL/MySQL)
- [ ] Set up HTTPS/SSL
- [ ] Configure CORS for production domain
- [ ] Set up email backend for notifications
- [ ] Configure static files serving
- [ ] Set up error logging and monitoring
- [ ] Configure backup strategy
- [ ] Set up CDN for static files
- [ ] Enable GZIP compression
- [ ] Configure rate limiting
- [ ] Set up health check endpoint

## Docker Configuration (Optional)

### Backend Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "equipment_api.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### Docker Compose

```yaml
version: '3'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - SECRET_KEY=your-secret
    volumes:
      - ./backend:/app

  frontend:
    build: ./frontend-web
    ports:
      - "3000:3000"

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=chem_equipment
      - POSTGRES_PASSWORD=password
```

## Environment-Specific Settings

Create separate settings files:

```
equipment_api/
├── settings/
│   ├── __init__.py
│   ├── base.py          # Common settings
│   ├── development.py   # Development overrides
│   ├── staging.py       # Staging overrides
│   └── production.py    # Production overrides
```

Use: `export DJANGO_SETTINGS_MODULE=equipment_api.settings.production`

---

For more details, see the main [README.md](README.md).
