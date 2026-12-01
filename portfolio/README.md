# warehouse_acceptance

Run the synthetic two-entity replay from the repo root.

```bash
python portfolio/warehouse_acceptance.py portfolio/scenario.json portfolio/trace.json
python -B -m unittest discover -s portfolio -v
```

The input wraps the standardized ROS 2 `GetEntityState` response as nested `result.result` and `state.pose.position`. Add the requested entity name and elapsed simulator time, with a reset sample at zero for each entity. `Result.RESULT_OK` is 1. Record samples through the deadline to distinguish timeouts from incomplete traces. Sample responses are synthesized, and the tool makes no ROS service calls. Upstream API reference is at https://github.com/ros-simulation/simulation_interfaces.

Upstream contract reference: [warehouse_simulation_script.py 的 GetEntityState 调用与 simulation_interfaces/msg/Result.msg](https://github.com/ros-simulation/simulation_interfaces_examples/tree/a9d9dbe1618957f7fe0c54be57b968443cb10855).
