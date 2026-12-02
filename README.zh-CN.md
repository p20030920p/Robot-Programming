# Robot Programming

[English](README.md) | 中文

基于 ROS 2 Jazzy 和 Gazebo Harmonic 的三轮全向机器人，使用 SLAM Toolbox 建图，并通过 Nav2 的 A\* 或 D\* Lite 进行导航。

[模型与场景](#模型与场景) · [SLAM 建图](#slam-建图) · [Nav2 导航](#nav2-导航) · [快速开始](#快速开始)

## 模型与场景

<p align="center">
  <a href="demo/model.mp4"><img src="demo/previews/model.gif" width="720" alt="Gazebo 中的三轮全向机器人和场地" /></a><br />
  <a href="demo/model.mp4">模型完整录像（MP4）</a>
</p>

## SLAM 建图

用键盘驾驶机器人探索场地，SLAM Toolbox 在 RViz 中实时更新栅格地图。

<p align="center">
  <a href="demo/slam.mp4"><img src="demo/previews/slam.gif" width="720" alt="键盘控制终端和 RViz 中逐步扩展的地图" /></a><br />
  <a href="demo/slam.mp4">建图完整录像（MP4）</a> ·
  <a href="slam/race_slam/maps/keyboard_map.yaml">地图 YAML</a> ·
  <a href="slam/race_slam/maps/keyboard_map.pgm">栅格地图（PGM）</a>
</p>

## Nav2 导航

### A\* 路径跟踪

<p align="center">
  <a href="demo/astar.mp4"><img src="demo/previews/astar.gif" width="720" alt="机器人跟踪 A* 规划的路径" /></a><br />
  <a href="demo/astar.mp4">A* 完整录像（MP4）</a>
</p>

### D\* Lite 绕障重规划

机器人驶向地图坐标 `(6.20, -1.80)` 处的原目标。机器人沿 10.14 米的原路线行驶到 49.4% 时，仿真中在原路径上加入一个红色方箱。激光雷达将障碍标记到代价地图，D* Lite 重新规划路径，机器人绕过方箱并继续驶向同一目标。

<p align="center">
  <a href="demo/dstar-lite.mp4"><img src="demo/previews/dstar-lite.gif" width="720" alt="Gazebo 中出现方箱后，RViz 的蓝色路径改道绕行" /></a><br />
  <a href="demo/dstar-lite.mp4">D* Lite 完整录像（MP4）</a>
</p>

终端显示障碍插入、路径更新以及到达结果 `NavigateToPose: SUCCEEDED`。

<p align="center">
  <a href="demo/terminal.png"><img src="demo/terminal.png" width="720" alt="终端中的 D* Lite 绕障和到达记录" /></a>
</p>

## 快速开始

在安装了 ROS 2 Jazzy 的 Ubuntu 24.04 上，从仓库根目录构建。

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
~~~

### 启动仿真

~~~bash
ros2 launch race_bringup sim_ros2_control.launch.py
~~~

### 用键盘建图

启动 SLAM Toolbox 后，在另一个已加载 ROS 2 和工作区环境的终端运行 `teleop_twist_keyboard`。用 `i` 和 `,` 前进或后退，用 `Shift+J` 和 `Shift+L` 横移。探索场地后按 `k` 停车，再从另一个已加载环境的终端保存地图。

~~~bash
ros2 launch race_slam mapping.launch.py
~~~

~~~bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
~~~

~~~bash
ros2 run nav2_map_server map_saver_cli -f ~/keyboard_map --fmt pgm \
  --ros-args -p use_sim_time:=true
~~~

### 运行 Nav2

退出建图后，每次启动选择一个规划器。两个命令都会加载仓库里的 [已保存地图](slam/race_slam/maps/race_map.yaml)。

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=astar
~~~

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=d_star_lite
~~~

在另一个已加载 ROS 环境的终端检查规划器并发送示例目标。

~~~bash
ros2 param get /planner_server GridBased.algorithm
ros2 run race_navigation nav2_example
~~~
