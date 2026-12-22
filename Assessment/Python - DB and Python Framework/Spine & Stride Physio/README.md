# Spine & Stride Physio

A Django-based physiotherapy clinic management website developed using Python, Django, and MySQL.

## Project Features

- Home page and physiotherapy service listings.
- Service types and pricing rules.
- Online appointment booking.
- Booking validation for phone numbers, dates, quantities, and home visits.
- Automatic booking amount calculation.
- Staff login and booking management.
- Booking status management: Booked, Done, and Cancelled.
- Booking search by name, phone number, and service.
- Booking statistics and amount summaries.
- MySQL database integration.

## Technology Stack

- Python 3.14
- Django 5.2.20
- MySQL 8.0
- PyMySQL
- HTML, CSS, JavaScript
- Bootstrap 5

## Project Structure

```text
Spine & Stride Physio/
│
├── .gitignore
├── README.md
├── myenv/
│   ├── Scripts/
│   └── myproject/
│       ├── manage.py
│       ├── myapp/
│       ├── myproject/
│       ├── rules/
│       ├── requirements.txt
│       └── try_rules.py
```

## Local Setup Instructions

### 1. Install Requirements

Install Python and MySQL on your computer.

### 2. Create MySQL Database

Create a database named:

```sql
CREATE DATABASE spine_stride_db;
```

### 3. Configure Environment Variables

Configure the following environment variables before running the project:

- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `MYSQL_HOST`
- `MYSQL_PORT`
- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`

Do not upload passwords or secret keys to GitHub.

### 4. Activate Virtual Environment

Open CMD from the project root:

```cmd
myenv\Scripts\activate
```

### 5. Install Dependencies

```cmd
cd myenv\myproject
pip install -r requirements.txt
```

### 6. Run Database Migrations

```cmd
python manage.py migrate
```

### 7. Create Admin User

```cmd
python manage.py createsuperuser
```

### 8. Start Development Server

```cmd
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## Booking Page Screenshot

Add the Booking Page screenshot here after capturing it from the running application.

## Deployment

PythonAnywhere deployment has not been completed.

## Author

Developed as part of the Python Database and Python Framework assignment.