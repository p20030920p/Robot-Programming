# Robot Programming

使用 Gazebo 中的三轮全向机器人完成 2D 激光雷达建图、Nav2 路径规划和运动控制。课程版运行环境为 ROS 2 Jazzy 和 Gazebo Harmonic。

[课程演示视频（MP4）](course-demo.mp4) · [English](README.md)

视频约 57 秒，00:00 展示模型和场景，00:04 开始 SLAM 建图，00:34 开始 Nav2 导航。

## 机器人和场景

`model/` 包含机器人 URDF、网格模型、Gazebo 场景和仿真启动文件。

| 机器人渲染 | 场景渲染 |
| --- | --- |
| ![Gazebo 中的三轮全向机器人](model/images/omni-robot.png) | ![Gazebo 中的场地](model/images/arena.png) |

## SLAM 建图

`slam/` 沿用 SLAM Toolbox，输入仿真激光雷达 `/scan` 和车轮里程计。导航默认加载原来保存的 [race_map.yaml](slam/race_slam/maps/race_map.yaml) 和 [race_map.pgm](slam/race_slam/maps/race_map.pgm)。

新视频展示地图从起点附近逐步扩展，最终保存为 294 × 295 栅格，分辨率为 0.05 米。[原建图过程截图](slam/images/original-mapping.png) · [原地图保存截图](slam/images/original-map-saved.png)

![新一次运行中的 Gazebo 场景和 RViz 建图](slam/images/mapping-run.png)

## Nav2 导航

`nav2/` 使用 AMCL 在已保存地图上定位，由原有的 MPPI 控制器以 Omni 模式跟踪路径。默认全局规划器 `GridBased` 沿用原来的 Nav2 Theta* 配置，同一规划服务也提供仓库已有的 A*（`AStar`）和 Dijkstra（`Dijkstra`）。

本仓的校验程序按 Nav2 官方 Simple Commander 的 `example_nav_to_pose.py` 流程运行。它让三个规划器分别计算到同一目标的路径，检查路径终点，再通过 `NavigateToPose` 让机器人实际驶向目标。[Simple Commander 示例](https://docs.nav2.org/rolling/configuration_and_development/simple_commander_api/simple_commander_api/) · [Theta* 配置](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/planners_plugins/thetastar/configuring_thetastar/) · [MPPI 配置](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/controller_plugins/mppi_controller/configuring_mppic/) · [NavFn 的 A* 和 Dijkstra 示例](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/planners_plugins/configuring_navfn/)

在录制的同一目标测试中，A* 和 Dijkstra 的路径均为 10.14 米，Theta* 的路径为 9.61 米。机器人由 Theta* 和 MPPI Omni 驶达目标，Nav2 返回 SUCCEEDED。

![Gazebo 和 RViz 中的实际导航](nav2/images/navigation-run.png)

## 运行

在已经安装 ROS 2 Jazzy 的 Ubuntu 24.04 中，从仓库根目录安装依赖并构建。

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
```

单独打开 Gazebo，查看机器人和场景。

```bash
ros2 launch race_bringup sim_ros2_control.launch.py
```

开始建图时，先退出单独运行的模型仿真。启动 SLAM 后，在另一个已加载 ROS 环境的终端运行键盘控制，根据终端提示驾驶机器人。走过场地后保存地图。[Nav2 SLAM 教程](https://docs.nav2.org/rolling/tutorials/general_tutorials/navigation2_with_slam/navigation2_with_slam/)

```bash
ros2 launch race_slam mapping.launch.py
```

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

```bash
ros2 run nav2_map_server map_saver_cli -f ~/robot_programming_map --fmt pgm \
  --ros-args -p use_sim_time:=true
```

导航前退出建图 launch，再启动 Nav2 读取原地图。可以在 RViz 使用 **Nav2 Goal** 发送目标，也可以在另一个已加载 ROS 环境的终端运行校验程序。

```bash
ros2 launch race_navigation localization_navigation.launch.py
```

```bash
ros2 run race_navigation nav2_example
```

基于原有 [Sim2Real-AlgoBench](https://github.com/p20030920p/Sim2Real-AlgoBench)。[MIT 许可证](LICENSE)
