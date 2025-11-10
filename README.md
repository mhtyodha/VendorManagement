# Vendor Management System

A comprehensive Python-based backend system for managing vendors and their contracts/services with automated reminder notifications.

## Features

- **Vendor CRUD Operations**: Create, Read, Update, and Delete vendors with fields:
  - name, contact_person, email, phone, status (Active/Inactive)
  
- **Service/Contract Management**: Each vendor can have multiple contracts/services with:
  - service_name, start_date, expiry_date, payment_due_date, amount, status (Active, Expired, Payment Pending, Completed)

- **Automated Reminders**: Daily scheduled job that:
  - Checks contracts expiring within 15 days
  - Checks payments due within 15 days
  - Sends email notifications with color-coded flags (yellow for expiring/due soon, red for overdue)

- **JWT Authentication**: Secure API access with JWT tokens

- **RESTful API**: Well-structured endpoints following REST best practices

## Tech Stack

- **Framework**: FastAPI
- **Database**: sqllite
- **Authentication**: JWT (python-jose)
- **Background Jobs**: APScheduler
- **Email Notifications**: SMTP
- **Validation**: Pydantic

## Project Structure

```
VendorManagement/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Application configuration
│   ├── database.py             # Database connection and session
│   ├── scheduler.py            # Scheduled jobs for reminders
│   ├── models/                 # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── vendor.py
│   │   ├── service.py
│   │   └── user.py
│   ├── schemas/                # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── vendor.py
│   │   ├── service.py
│   │   └── user.py
│   ├── routes/                 # API routes
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── vendors.py
│   │   └── services.py
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── vendor_service.py
│   │   └── service_service.py
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       ├── auth.py             # JWT authentication
│       └── email.py            # Email notifications
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Database Schema

### Vendors Table
- `id` (Integer, Primary Key)
- `name` (String, Required)
- `contact_person` (String, Required)
- `email` (String, Required, Indexed)
- `phone` (String, Optional)
- `status` (Enum: Active/Inactive)

### Services Table
- `id` (Integer, Primary Key)
- `service_name` (String, Required)
- `start_date` (Date, Required)
- `expiry_date` (Date, Required, Indexed)
- `payment_due_date` (Date, Required, Indexed)
- `amount` (Numeric, Required)
- `status` (Enum: Active, Expired, Payment Pending, Completed)
- `vendor_id` (Integer, Foreign Key to Vendors)

### Users Table
- `id` (Integer, Primary Key)
- `username` (String, Unique, Required)
- `email` (String, Unique, Required)
- `hashed_password` (String, Required)
- `is_active` (Boolean, Default: True)

## Setup and Installation

### Prerequisites

- Python 3.11+
- PostgreSQL 12+
- pip

### Local Setup

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**:
   ```bash
   createdb vendormanagement
   ```

5. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and update the following:
   - `DATABASE_URL`: Your sqllite connection string
   - `SECRET_KEY`: A strong random secret key for JWT
   - `SMTP_*`: Your SMTP configuration for email notifications

6. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`
   - API Documentation: `http://localhost:8000/docs`
   - Alternative docs: `http://localhost:8000/redoc`

### Docker Setup

1. **Build and run with Docker Compose**:
   ```bash
   docker-compose up -d
   ```

   This will:
   - Start a PostgreSQL container
   - Start the API container
   - Automatically create database tables

2. **View logs**:
   ```bash
   docker-compose logs -f api
   ```

3. **Stop containers**:
   ```bash
   docker-compose down
   ```

## API Documentation

### Authentication Endpoints

#### Register User
```http
POST /auth/register
Content-Type: application/json

{
  "username": "admin",
  "email": "admin@example.com",
  "password": "securepassword"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=admin&password=securepassword
```

**Response**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

Use the `access_token` in subsequent requests:
```http
Authorization: Bearer <access_token>
```

### Vendor Endpoints

#### Get All Vendors (Paginated)
```http
GET /vendors?page=1&page_size=10&search=ABC
Authorization: Bearer <token>
```

**Response**:
```json
{
  "data": [
    {
      "id": 1,
      "name": "ABC Corporation",
      "contact_person": "John Doe",
      "email": "john@abccorp.com",
      "phone": "+1-234-567-8900",
      "status": "Active",
      "services": [
        {
          "id": 1,
          "service_name": "Cloud Hosting",
          "start_date": "2024-01-01",
          "expiry_date": "2024-12-31",
          "payment_due_date": "2024-12-15",
          "amount": "5000.00",
          "status": "Active",
          "vendor_id": 1
        }
      ]
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 10,
    "total": 1,
    "pages": 1
  }
}
```

#### Create Vendor
```http
POST /vendors
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "ABC Corporation",
  "contact_person": "John Doe",
  "email": "john@abccorp.com",
  "phone": "+1-234-567-8900",
  "status": "Active"
}
```

#### Update Vendor
```http
PUT /vendors/{vendor_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "ABC Corporation Updated",
  "status": "Inactive"
}
```

#### Delete Vendor
```http
DELETE /vendors/{vendor_id}
Authorization: Bearer <token>
```

### Service Endpoints

#### Get Services Expiring Soon
```http
GET /services/expiring-soon
Authorization: Bearer <token>
```

**Response**:
```json
{
  "data": [
    {
      "id": 1,
      "service_name": "Cloud Hosting",
      "vendor_id": 1,
      "vendor_name": "ABC Corporation",
      "expiry_date": "2024-12-20",
      "amount": 5000.00,
      "status": "Active",
      "color_code": "yellow",
      "days_until_expiry": 10
    }
  ],
  "count": 1,
  "message": "Services expiring within 15 days"
}
```

#### Get Services with Payment Due
```http
GET /services/payment-due
Authorization: Bearer <token>
```

**Response**:
```json
{
  "data": [
    {
      "id": 1,
      "service_name": "Cloud Hosting",
      "vendor_id": 1,
      "vendor_name": "ABC Corporation",
      "payment_due_date": "2024-12-15",
      "amount": 5000.00,
      "status": "Active",
      "color_code": "yellow",
      "days_until_due": 5
    },
    {
      "id": 2,
      "service_name": "Software License",
      "vendor_id": 2,
      "vendor_name": "XYZ Inc",
      "payment_due_date": "2024-11-20",
      "amount": 3000.00,
      "status": "Payment Pending",
      "color_code": "red",
      "days_overdue": 10
    }
  ],
  "count": 2,
  "message": "Services with payment due within 15 days or overdue"
}
```

#### Update Service Status
```http
PUT /services/{service_id}/status
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "Completed"
}
```

## Design Decisions

### Database Choice
- **PostgreSQL**: Chosen for its robustness, ACID compliance, and excellent support for complex queries and relationships.

### Framework Choice
- **FastAPI**: Selected for its:
  - Automatic API documentation (Swagger/OpenAPI)
  - High performance (async support)
  - Built-in data validation with Pydantic
  - Type hints support
  - Modern Python features

### Authentication
- **JWT**: Stateless authentication suitable for REST APIs, allowing scalability without session management.

### Background Jobs
- **APScheduler**: Lightweight scheduler that runs in the same process, suitable for simple reminder tasks. For production with high volume, consider Celery with Redis/RabbitMQ.

### Email Notifications
- **SMTP**: Standard approach using Python's built-in `smtplib`. Configurable via environment variables for flexibility.

### Color Coding
- **Yellow**: Services expiring or with payment due within 15 days
- **Red**: Services with overdue payments

## Assumptions

1. **Reminder Frequency**: Daily checks at 9:00 AM (configurable in scheduler)
2. **Reminder Window**: 15 days before expiry/payment due (configurable via `REMINDER_DAYS`)
3. **Email Notifications**: Sent to vendor's contact email address
4. **Service Status**: Automatically updated based on expiry dates (can be enhanced)
5. **Pagination**: Default page size of 10, maximum 100 items per page
6. **Timezone**: All dates are stored and processed in UTC (can be configured)

## Testing

### Manual Testing with cURL

1. **Register a user**:
   ```bash
   curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"username":"testuser","email":"test@example.com","password":"testpass123"}'
   ```

2. **Login**:
   ```bash
   curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=testuser&password=testpass123"
   ```

3. **Create a vendor** (replace `<token>` with actual token):
   ```bash
   curl -X POST "http://localhost:8000/vendors" \
     -H "Authorization: Bearer <token>" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Test Vendor",
       "contact_person": "Jane Doe",
       "email": "jane@testvendor.com",
       "phone": "+1-555-1234",
       "status": "Active"
     }'
   ```

## Production Considerations

1. **Security**:
   - Use strong, randomly generated `SECRET_KEY`
   - Enable HTTPS
   - Implement rate limiting
   - Add input validation and sanitization
   - Use environment variables for sensitive data

2. **Database**:
   - Set up database backups
   - Use connection pooling
   - Add database indexes for frequently queried fields

3. **Email**:
   - Use a dedicated email service (SendGrid, AWS SES, etc.) for production
   - Implement email queue for reliability
   - Add email templates

4. **Monitoring**:
   - Add logging (structured logging with Python logging)
   - Set up health checks
   - Monitor scheduled jobs
   - Track API metrics

5. **Scaling**:
   - Consider Celery for distributed task processing
   - Use Redis for caching
   - Implement database read replicas for high read traffic

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions, please refer to the API documentation at `/docs` endpoint or review the code structure.

