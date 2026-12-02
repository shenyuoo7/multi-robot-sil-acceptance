import unittest

from warehouse_acceptance import assess


def position(entity, t, x, y, code=1):
    return {"entity": entity, "sim_time_sec": t, "result": {"result": code},
            "state": {"pose": {"position": {"x": x, "y": y}}}}


class WarehouseAcceptanceTest(unittest.TestCase):
    def setUp(self):
        self.spec = {
            "deadline_sec": 10, "start_tolerance_m": 0.1, "goal_tolerance_m": 0.2,
            "entities": {"/Dingo": {"start_xy": [0, 0], "goal_xy": [3, 0]},
                         "/Dingo2": {"start_xy": [0, 1], "goal_xy": [3, 1]}},
        }

    def test_multiple_entities_have_distinct_outcomes(self):
        trace = [
            position("/Dingo", 0, 0, 0), position("/Dingo2", 0, 0, 1),
            position("/Dingo", 5, 2.9, 0), position("/Dingo2", 10, 1, 1),
            position("/Dingo2", 11, 3, 1),
        ]
        result = assess(self.spec, trace)
        self.assertEqual(result["/Dingo"], {"status": "arrived", "time_sec": 5})
        self.assertEqual(result["/Dingo2"]["status"], "timeout")

    def test_service_error_and_start_drift_are_distinguished(self):
        trace = [position("/Dingo", 0, 0, 0, 102), position("/Dingo2", 0, 0, 1.5)]
        result = assess(self.spec, trace)
        self.assertEqual(result["/Dingo"]["status"], "state_unavailable")
        self.assertEqual(result["/Dingo2"]["status"], "start_mismatch")

    def test_incomplete_trace_stays_inconclusive(self):
        result = assess(self.spec, [position("/Dingo", 0, 0, 0), position("/Dingo", 3, 1, 0)])
        self.assertEqual(result["/Dingo"]["status"], "incomplete")
        self.assertEqual(result["/Dingo2"]["status"], "missing_entity")
