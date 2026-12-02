# 仓储多机器人导航轨迹与到点验收系统

读取 ROS 2 仿真状态响应及车辆验收配置，针对每辆车核对重置位置、目标半径和时限。结果区分准时到达、超时、服务异常与轨迹不完整，可回查首次到点时间。

**[查看核心源码 · `warehouse_acceptance.py`](warehouse_acceptance.py)**

[test_portfolio.py](test_portfolio.py) · [scenario.json](scenario.json) · [trace.json](trace.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python warehouse_acceptance.py scenario.json trace.json
python -B -m unittest discover -s . -v
```

## 验证范围

回放时限为 10 秒、目标容差为 0.2 米的合成双车轨迹，一车在第 5 秒距目标 0.1 米，判为到点。另一车第 11 秒才抵达，按时限判为超时。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 simulation_interfaces_examples。[来源与对应版本](UPSTREAM.md)
