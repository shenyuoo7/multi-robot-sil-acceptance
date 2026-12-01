"""Score multiple entities from recorded ROS simulation-interface responses."""
import argparse
from collections import defaultdict
import json
import math
from pathlib import Path


RESULT_OK = 1


def _finite(value, label):
    if type(value) not in (float, int) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    return value


def _xy(coords):
    if len(coords) != 2:
        raise ValueError("coordinates must have two components")
    return tuple(_finite(value, "coordinate") for value in coords)


def assess(spec, trace):
    deadline, start_tolerance, goal_tolerance = (
        _finite(spec[field], field) for field in ("deadline_sec", "start_tolerance_m", "goal_tolerance_m")
    )
    if min(deadline, start_tolerance, goal_tolerance) <= 0 or not spec["entities"]:
        raise ValueError("positive tolerances, a positive deadline and entities are required")
    samples = defaultdict(list)
    for entry in trace:
        name = entry["entity"]
        if name in spec["entities"]:
            stamp = _finite(entry["sim_time_sec"], "sim_time_sec")
            if stamp < 0 or (samples[name] and stamp <= samples[name][-1][0]):
                raise ValueError(f"unordered or duplicate sim_time_sec for {name}")
            samples[name].append((stamp, entry))

    results = {}
    for name, entity in spec["entities"].items():
        start, goal = _xy(entity["start_xy"]), _xy(entity["goal_xy"])
        status = {"status": "missing_entity"}
        for index, (stamp, sample) in enumerate(samples[name]):
            if stamp > deadline:
                break
            if sample["result"]["result"] != RESULT_OK:
                status = {"status": "state_unavailable", "time_sec": stamp,
                          "result_code": sample["result"]["result"]}
                break
            point = sample["state"]["pose"]["position"]
            actual = _xy((point["x"], point["y"]))
            if index == 0 and stamp != 0:
                status = {"status": "missing_reset_sample"}
                break
            if index == 0 and math.dist(start, actual) > start_tolerance:
                status = {"status": "start_mismatch", "time_sec": stamp}
                break
            if math.dist(goal, actual) <= goal_tolerance:
                status = {"status": "arrived", "time_sec": stamp}
                break
            status = {"status": "incomplete"}
        if status["status"] == "missing_entity" and samples[name]:
            status = {"status": "missing_reset_sample"}
        if status["status"] == "incomplete" and samples[name][-1][0] >= deadline:
            status = {"status": "timeout", "time_sec": deadline}
        results[name] = status
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    spec = json.loads(args.scenario.read_text(encoding="utf-8"))
    trace = json.loads(args.trace.read_text(encoding="utf-8"))
    print(json.dumps(assess(spec, trace), indent=2))


if __name__ == "__main__":
    main()
