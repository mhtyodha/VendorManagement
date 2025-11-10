# Quick Start Guide

## Prerequisites

- Python 3.11+
- PostgreSQL 12+
- pip

## Setup Steps

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Database

```bash
# Create PostgreSQL database
createdb vendormanagement

# Or using psql:
psql -U postgres
CREATE DATABASE vendormanagement;
```

### 4. Configure Environment Variables

```bash
# Run setup script
./setup_env.sh

# Or manually create .env file
cp .env.example .env
# Edit .env with your settings
```

Update `.env` with:
- `DATABASE_URL`: Your PostgreSQL connection string
- `SECRET_KEY`: A strong random secret key (run: `python -c 'import secrets; print(secrets.token_urlsafe(32))'`)
- `SMTP_*`: Your email SMTP settings (optional for testing)

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- API: `http://localhost:8000`
- Documentation: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## Quick Test

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Save the `access_token` from the response.

### 3. Create a Vendor

```bash
curl -X POST "http://localhost:8000/vendors" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ABC Corporation",
    "contact_person": "John Doe",
    "email": "john@abccorp.com",
    "phone": "+1-234-567-8900",
    "status": "Active"
  }'
```

### 4. Get All Vendors

```bash
curl -X GET "http://localhost:8000/vendors?page=1&page_size=10" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Get Services Expiring Soon

```bash
curl -X GET "http://localhost:8000/services/expiring-soon" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 6. Get Services with Payment Due

```bash
curl -X GET "http://localhost:8000/services/payment-due" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Docker Setup (Alternative)

### Using Docker Compose

```bash
# Build and start containers
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop containers
docker-compose down
```

The API will be available at `http://localhost:8000`

## Notes

- The scheduler runs daily at 9:00 AM to check for expiring services and payment due dates
- Email notifications require SMTP configuration in `.env`
- All dates are stored in UTC
- Default reminder window is 15 days (configurable via `REMINDER_DAYS`)

