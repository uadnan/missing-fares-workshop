"""Turns distance, traffic and demand into a fare in rupees."""
BASE_FARE = 120
PER_KM = 42
PER_MINUTE = 5
MINIMUM_FARE = 200


def calculate_fare(distance_km, speed_kmh, demand=1.0):
    minutes = distance_km / speed_kmh * 60
    fare = (BASE_FARE + PER_KM * distance_km + PER_MINUTE * minutes) * demand
    return max(MINIMUM_FARE, int(round(fare / 10.0)) * 10)
