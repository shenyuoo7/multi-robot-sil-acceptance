# 仓储多机器人导航轨迹与到点验收系统

同一批配送车可能先后到站。验收程序读取仿真轨迹、目标半径和时限，逐车报告首次到点时间，并标出迟到或记录不完整的车辆。下面的样例使用保存的轨迹，可以离线重放。

## 按车辆核对到点时间

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/multi-robot-sil-acceptance
python warehouse_acceptance.py scenario.json trace.json
python -B -m unittest discover -s . -v
```

回放时限为 10 秒、目标容差为 0.2 米的合成双车轨迹，一车在第 5 秒距目标 0.1 米，判为到点。另一车第 11 秒才抵达，按时限判为超时。

## 实现与文档

- [查看核心源码 · warehouse_acceptance.py](project-extensions/multi-robot-sil-acceptance/warehouse_acceptance.py)
- [仿真服务入口](src/Server.cc) · [仿真系统插件](src/systems) · [世界与机器人场景](examples/worlds) · [仿真测试](test)
- [ROS 2 多车启动](ros2/navigation2/nav2_bringup/launch/cloned_multi_tb3_simulation_launch.py) · [仓储地图](ros2/navigation2/nav2_bringup/maps/warehouse.yaml) · [导航参数](ros2/navigation2/nav2_bringup/params) · [导航示例](ros2/navigation2/nav2_bringup/README.md)
- [接口、输入格式与示例](project-extensions/multi-robot-sil-acceptance/IMPLEMENTATION.md)

## 开源组件与许可

Gazebo Sim 提供仿真世界与状态服务。Navigation2 提供 ROS 2 多车导航。 [Gazebo Sim 固定版本](https://github.com/gazebosim/gz-sim/tree/1a3bfbd602470e25539a40c4648d4d3e17284583) · [构建文档](README.upstream.md) · [许可说明](LICENSE) · [Navigation2 Jazzy](https://github.com/ros-navigation/navigation2/tree/c7046550547d382a5186d106b0895eda02485d7c) · [导航栈许可](ros2/navigation2/LICENSE)
