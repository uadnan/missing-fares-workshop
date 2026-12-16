"""Handles one fare request from the queue and sends the fare to the app."""
import json
import logging
import time

from . import traffic_client
from .fare import calculate_fare

log = logging.getLogger("fare-service")


class InvalidRequest(Exception):
    pass


def check_age(request, received_at):
    age_ms = round((received_at - request["requested_at"]) * 1000)
    if age_ms < 0:
        raise InvalidRequest(f"request time is {-age_ms} ms in the future")
    return age_ms


def handle(request, send, received_at=None):
    """Send a fare for the request. Returns True if a fare was sent."""
    received_at = received_at or time.time()
    step = "check_request"
    try:
        check_age(request, received_at)
        step = "traffic_lookup"
        speed, source = traffic_client.get_speed(request["pickup"], request["dropoff"])
        step = "calculate"
        fare = calculate_fare(request["distance_km"], speed, request.get("demand", 1.0))
        step = "send"
        send({"request_id": request["request_id"], "fare_pkr": fare, "traffic": source})
    except Exception as error:
        log.error(json.dumps({
            "event": "fare_failed", "request_id": request["request_id"], "step": step,
            "error": f"{type(error).__name__}: {error}",
        }))
        return False
    return True
