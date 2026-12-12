from fastapi import FastAPI

app = FastAPI(title="VenueVista Events API")


cities = [
    {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 12},
    {"name": "Mumbai", "state": "Maharashtra", "venue_count": 25},
    {"name": "Jaipur", "state": "Rajasthan", "venue_count": 8},
    {"name": "Delhi", "state": "Delhi", "venue_count": 30},
    {"name": "Bengaluru", "state": "Karnataka", "venue_count": 18},
    {"name": "Pune", "state": "Maharashtra", "venue_count": 15}
]


@app.get("/cities")
def get_cities():
    return cities