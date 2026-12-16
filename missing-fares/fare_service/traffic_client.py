"""Looks up live traffic speed from the outside traffic provider."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

TRAFFIC_URL = os.environ.get("TRAFFIC_URL", "http://traffic.example.invalid/v1/speed")
TIMEOUT_SECONDS = 1.0

# If the provider has a problem, use the last speed we saved for the route.
PROVIDER_ERRORS = (TimeoutError, urllib.error.URLError)

_saved_speeds = {}


def fetch_live_speed(pickup, dropoff):
    query = urllib.parse.urlencode({"from": pickup, "to": dropoff})
    with urllib.request.urlopen(f"{TRAFFIC_URL}?{query}", timeout=TIMEOUT_SECONDS) as reply:
        return float(json.load(reply)["speed_kmh"])


def save_speed(pickup, dropoff, speed_kmh, now=None):
    _saved_speeds[(pickup, dropoff)] = (speed_kmh, now or time.time())


def get_speed(pickup, dropoff):
    """Return (speed_kmh, source), where source is 'live' or 'saved'."""
    try:
        speed = fetch_live_speed(pickup, dropoff)
    except PROVIDER_ERRORS:
        if (pickup, dropoff) not in _saved_speeds:
            raise
        speed, _saved_at = _saved_speeds[(pickup, dropoff)]
        return speed, "saved"
    save_speed(pickup, dropoff, speed)
    return speed, "live"
