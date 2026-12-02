# 仓储多机器人导航轨迹与到点验收系统

Gazebo Sim 提供世界加载、仿真服务与系统插件。仓储验收扩展使用离线事件样本；在线 ROS 2 接入与多车联调需另行验证。

## 系统源码

系统采用 [gz-sim](https://github.com/gazebosim/gz-sim/tree/1a3bfbd602470e25539a40c4648d4d3e17284583) 的源码快照，点击下列目录或文件即可查看实现。

- [仿真服务入口](src/Server.cc)
- [仿真系统插件](src/systems)
- [世界与机器人场景](examples/worlds)
- [仿真测试](test)

[原工程构建与运行说明](README.upstream.md)

## ROS 2 多机器人导航

导航栈使用 [Navigation2 的 Jazzy 版本](https://github.com/ros-navigation/navigation2/tree/c7046550547d382a5186d106b0895eda02485d7c)，保留各包许可和源文件。

- [多机器人仿真启动](ros2/navigation2/nav2_bringup/launch/cloned_multi_tb3_simulation_launch.py) · [双车独立配置的启动示例](ros2/navigation2/nav2_bringup/launch/unique_multi_tb3_simulation_launch.py)
- [仓库栅格地图](ros2/navigation2/nav2_bringup/maps/warehouse.yaml) · [导航参数](ros2/navigation2/nav2_bringup/params) · [安装与运行示例](ros2/navigation2/nav2_bringup/README.md)
- [路径规划服务](ros2/navigation2/nav2_planner) · [运动控制服务](ros2/navigation2/nav2_controller) · [导航行为树](ros2/navigation2/nav2_bt_navigator)

## 本仓库扩展

**[查看核心源码 · `warehouse_acceptance.py`](project-extensions/multi-robot-sil-acceptance/warehouse_acceptance.py)**

[扩展说明、输入样例及运行步骤](project-extensions/multi-robot-sil-acceptance/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/multi-robot-sil-acceptance`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。
