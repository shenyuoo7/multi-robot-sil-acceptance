# 仓储多机器人导航轨迹与到点验收系统

Gazebo Sim 提供世界加载、仿真服务与系统插件。仓储验收扩展使用离线事件样本；在线 ROS 2 接入与多车联调需另行验证。

## 系统源码

系统采用 [gz-sim](https://github.com/gazebosim/gz-sim/tree/1a3bfbd602470e25539a40c4648d4d3e17284583) 的源码快照，点击下列目录或文件即可查看实现。

- [仿真服务入口](src/Server.cc)
- [仿真系统插件](src/systems)
- [世界与机器人场景](examples/worlds)
- [仿真测试](test)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `warehouse_acceptance.py`](project-extensions/multi-robot-sil-acceptance/warehouse_acceptance.py)**

[扩展说明、输入样例及运行步骤](project-extensions/multi-robot-sil-acceptance/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/multi-robot-sil-acceptance`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

