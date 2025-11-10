#!/bin/bash
# Setup script for Vendor Management System

echo "Setting up Vendor Management System..."

# Create .env file from example if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cat > .env << EOF
# Database Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/vendormanagement

# JWT Configuration
SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS Origins (comma-separated)
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# SMTP Configuration for Email Notifications
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM_EMAIL=noreply@vendormanagement.com

# Reminder Settings
REMINDER_DAYS=15
EOF
    echo ".env file created. Please update it with your configuration."
else
    echo ".env file already exists."
fi

echo "Setup complete!"
echo "Next steps:"
echo "1. Update .env file with your database and SMTP settings"
echo "2. Create PostgreSQL database: createdb vendormanagement"
echo "3. Install dependencies: pip install -r requirements.txt"
echo "4. Run the application: uvicorn app.main:app --reload"

