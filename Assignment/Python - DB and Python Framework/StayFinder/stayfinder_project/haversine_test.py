
from listings.utils import haversine


# Test 1: Ahmedabad to Vadodara
distance = haversine(
    23.0225, 72.5714,
    22.3072, 73.1812
)

print("Ahmedabad to Vadodara:", distance, "km")

assert 95 <= distance <= 115


# Test 2: Same location
same_distance = haversine(
    23.0225, 72.5714,
    23.0225, 72.5714
)

print("Same location:", same_distance, "km")

assert same_distance == 0

print("All tests passed successfully!")
