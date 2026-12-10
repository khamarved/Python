# Suraksha Vaccination Centre API

**Live API:** https://vedkhamar.pythonanywhere.com/api/v1/

**GitHub Repository:** https://github.com/khamarved/Python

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
- Custom API error responses.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/` | API Root |
| GET | `/api/v1/slots/` | List vaccination slots |
| GET | `/api/v1/slots/<id>/` | Slot details |
| POST | `/api/v1/bookings/` | Create booking |
| GET | `/api/v1/bookings/` | List bookings (authenticated staff) |
| GET | `/api/v1/bookings/<id>/` | Booking details |
| PATCH | `/api/v1/bookings/<id>/` | Update or cancel booking |
| POST | `/api/token/` | Generate authentication token |
| GET | `/api/v1/summary/` | Booking and revenue summary (staff only) |

## Local Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/khamarved/Python.git
```

Open the project folder:

```bash
cd "Python/Assessment/Django REST Framework (REST API Development)/Suraksha_vaccination_api"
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

Set the following environment variable:

- `SECRET_KEY`

Do not commit secret keys, passwords or authentication tokens to GitHub.

### 6. Run database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the API

http://127.0.0.1:8000/api/v1/

## Authentication

Token authentication is used for protected staff operations.

Generate a token by sending a POST request to:

```text
https://vedkhamar.pythonanywhere.com/api/token/
```

Send the staff username and password as JSON:

```json
{
    "username": "YOUR_STAFF_USERNAME",
    "password": "YOUR_PASSWORD"
}
```

Use the generated token in the request header:

```text
Authorization: Token YOUR_TOKEN
```

Never share your authentication token publicly.

## Testing

The Postman collection containing assessment test cases Q1 to Q11 is available in:

```text
postman/Suraksha_Vaccination_API.postman_collection.json
```

## Screenshots

The project includes the API screenshot:

![Suraksha Vaccination API](api_screenshot.png)

Additional live deployment screenshots can be added here.

## Deployment

The project is deployed on **PythonAnywhere**.

**Live API Root:**

https://vedkhamar.pythonanywhere.com/api/v1/

**Slots API:**

https://vedkhamar.pythonanywhere.com/api/v1/slots/

**Bookings API:**

https://vedkhamar.pythonanywhere.com/api/v1/bookings/

**Hosting Platform:** PythonAnywhere (Free Plan)

