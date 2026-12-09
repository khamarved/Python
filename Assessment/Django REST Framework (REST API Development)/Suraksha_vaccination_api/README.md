
# Suraksha Vaccination Centre API

**Live API:** To be added after PythonAnywhere deployment.

## Project Overview

Suraksha Vaccination Centre API is a Django REST Framework based API developed for managing vaccination slots and bookings for Dr. Mansi Shah's vaccination centre in Bodakdev, Ahmedabad.

## Technologies Used

- Python 3
- Django
- Django REST Framework
- SQLite
- Token Authentication

## Features

- View available vaccination slots.
- Filter slots by vaccine type.
- Sort slots by date and available seats.
- Book vaccination slots.
- Validate mobile numbers and booking quantity.
- Calculate vaccination charges.
- Cancel bookings.
- View booking and revenue summary for staff users.
- Token-based authentication.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/` | API Root |
| GET | `/api/v1/slots/` | List vaccination slots |
| GET | `/api/v1/slots/<id>/` | Slot details |
| POST | `/api/v1/bookings/` | Create booking |
| GET | `/api/v1/bookings/` | List bookings (staff only) |
| GET | `/api/v1/bookings/<id>/` | Booking details (staff only) |
| PATCH | `/api/v1/bookings/<id>/` | Update or cancel booking (staff only) |
| POST | `/api/token/` | Generate authentication token |
| GET | `/api/v1/summary/` | Booking and revenue summary (staff only) |

## Local Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd suraksha-vaccination-api
```

### 2. Create a virtual environment

```bash
python -m venv myenv
```

### 3. Activate virtual environment

Windows:

```cmd
myenv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Set the following environment variable before running the project:

- `SECRET_KEY`

Do not commit secret keys or passwords to GitHub.

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the API

```text
http://127.0.0.1:8000/api/v1/
```

## Authentication

Token authentication is used for staff-only operations.

Generate a token by sending a POST request to:

```text
/api/token/
```

Send the staff username and password as form data.

Use the generated token in the request header:

```text
Authorization: Token YOUR_TOKEN
```

## Testing

The Postman collection containing assessment test cases Q1 to Q11 is available in:

```text
postman/Suraksha_Vaccination_API.postman_collection.json
```

## Screenshots
![Suraksha Vaccination API](api_screenshot.png)

Browsable API screenshots will be added here.

## Deployment

The project is intended to be deployed on PythonAnywhere.

**Live API URL:** To be added after deployment.
