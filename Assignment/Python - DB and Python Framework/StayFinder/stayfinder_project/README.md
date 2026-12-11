# StayNest – PG Finder and Booking System

StayNest is a Django-based PG (Paying Guest) Finder and Booking System. It helps students and working professionals find suitable PG accommodations in Ahmedabad.

## Features

- User registration and login.
- Separate Owner and Tenant roles.
- Owner dashboard to manage PG listings.
- Tenant dashboard to explore available PGs.
- Search and filter PGs by locality, gender and rent.
- PG details with Google Maps location.
- Nearby PG finder using geographical distance calculation.
- PG booking and token payment integration using Razorpay.
- My Bookings page to view booking history and payment status.
- Email OTP-based password reset.
- User profile management.
- Django Admin panel for managing PGs and bookings.
- Email and SMS integration support.

## Technologies Used

- Python
- Django
- MySQL
- HTML, CSS and Bootstrap
- JavaScript
- Razorpay
- Google Maps
- Google OAuth
- Twilio

## Live URL

Not deployed yet. The project is currently available for local development and testing.

## Environment Variables

The project uses environment variables for sensitive information and configuration.

The following environment variable names are used:

```text
SECRET_KEY
DEBUG
ALLOWED_HOSTS

DB_NAME
DB_USER
DB_PASSWORD
DB_HOST
DB_PORT

EMAIL_HOST
EMAIL_HOST_USER
EMAIL_HOST_PASSWORD
USE_SMTP

GOOGLE_CLIENT_ID
GOOGLE_CLIENT_SECRET

RAZORPAY_KEY_ID
RAZORPAY_KEY_SECRET

TWILIO_ACCOUNT_SID
TWILIO_AUTH_TOKEN
TWILIO_FROM
```

Never upload your actual `.env` file, passwords or secret keys to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd stayfinder_project
```

### 2. Create a virtual environment

```bash
py -m venv myenv
```

### 3. Activate the virtual environment

```bash
myenv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local `.env` file by copying the example file:

```cmd
copy .env.example .env
```

Open the `.env` file and enter your own database credentials and other required settings.

Keep your secret keys and passwords private.

### 6. Create MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE stayfinder_db;
```

Make sure the database name and credentials in `.env` match your MySQL configuration.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create an admin user

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

### 10. Open the project

Visit the following URL in your browser:

http://127.0.0.1:8000/

## Admin Panel

Open:

http://127.0.0.1:8000/admin/

Login using your superuser credentials.

## Project Status

The StayNest project is developed using Django and MySQL. Core features, PG search, nearby PG finder, booking management and admin functionality have been tested locally.