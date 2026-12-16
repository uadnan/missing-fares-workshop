import unittest
from unittest import mock

from fare_service import handler, traffic_client
from fare_service.fare import calculate_fare

REQUEST = {"request_id": "r-1", "requested_at": 1000.0, "pickup": "Railway Station",
           "dropoff": "University Gate", "distance_km": 6.0, "demand": 1.0}


class FareTests(unittest.TestCase):
    def setUp(self):
        traffic_client._saved_speeds.clear()

    def test_slow_traffic_costs_more(self):
        self.assertGreater(calculate_fare(6, 12), calculate_fare(6, 30))

    def test_short_trip_uses_minimum_fare(self):
        self.assertEqual(calculate_fare(0.5, 30), 200)

    def test_sends_fare_with_live_traffic(self):
        sent = []
        with mock.patch.object(traffic_client, "fetch_live_speed", return_value=24.0):
            self.assertTrue(handler.handle(REQUEST, sent.append, received_at=1000.05))
        self.assertEqual(sent[0]["traffic"], "live")

    def test_uses_saved_speed_when_provider_times_out(self):
        traffic_client.save_speed("Railway Station", "University Gate", 20.0)
        sent = []
        with mock.patch.object(traffic_client, "fetch_live_speed", side_effect=TimeoutError):
            self.assertTrue(handler.handle(REQUEST, sent.append, received_at=1000.05))
        self.assertEqual(sent[0]["traffic"], "saved")


if __name__ == "__main__":
    unittest.main()
