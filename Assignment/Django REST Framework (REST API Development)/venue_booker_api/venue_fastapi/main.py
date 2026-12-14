
from datetime import datetime, timezone
from decimal import Decimal
from typing import Literal

from fastapi import FastAPI, status
from pydantic import BaseModel, Field


app = FastAPI(title="VenueVista Events API")


# Cities Data
cities = [
    {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 12},
    {"name": "Mumbai", "state": "Maharashtra", "venue_count": 25},
    {"name": "Jaipur", "state": "Rajasthan", "venue_count": 8},
    {"name": "Delhi", "state": "Delhi", "venue_count": 30},
    {"name": "Bengaluru", "state": "Karnataka", "venue_count": 18},
    {"name": "Pune", "state": "Maharashtra", "venue_count": 15}
]


venues = []



class Venue(BaseModel):
    name: str
    city: str
    venue_type: Literal["HALL", "LAWN", "TERRACE"]
    capacity: int = Field(ge=10)
    price_per_day: Decimal = Field(gt=0)
    is_outdoor: bool = False
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


@app.get("/cities")
def get_cities():
    return cities


# GET Venues API
@app.get("/venues")
def get_venues():
    return venues


# POST Venue API
@app.post("/venues", status_code=status.HTTP_201_CREATED)
def create_venue(venue: Venue):
    venues.append(venue)
    return venue


class PriceHintRequest(BaseModel):
    capacity: int
    is_outdoor: bool


@app.post("/price-hint")
def get_price_hint(data: PriceHintRequest):
    suggested_price = (data.capacity * 150)

    if data.is_outdoor:
        suggested_price += 5000

    return {
        "suggested_price": suggested_price
    }