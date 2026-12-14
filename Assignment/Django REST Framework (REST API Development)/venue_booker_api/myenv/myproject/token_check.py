from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json

BASE_URL = "http://127.0.0.1:8000"
USERNAME = "asha_organiser"
PASSWORD = "asha@123"

# Get token
data = urlencode({
    "username": USERNAME,
    "password": PASSWORD
}).encode()

request = Request(f"{BASE_URL}/api/token/", data=data)

with urlopen(request) as response:
    token = json.loads(response.read().decode())["token"]

print("Token received successfully")

# Test correct token
request = Request(
    f"{BASE_URL}/api/venues/",
    headers={"Authorization": f"Token {token}"}
)

with urlopen(request) as response:
    print("Correct token status:", response.status)

# Test wrong token
request = Request(
    f"{BASE_URL}/api/venues/",
    headers={"Authorization": "Token wrongtoken123"}
)

try:
    urlopen(request)
except HTTPError as error:
    print("Wrong token status:", error.code)