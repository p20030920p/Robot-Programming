# Robot Programming

[English](README.md) | 中文

三轮全向机器人的仿真、键盘控制建图与 Nav2 导航。

## 背景

这个场景来自我本科期间的一场小型机器人竞赛。完整任务是先建图并导航到目标点，再识别墙上的绿色标记，最后精确驶入指定区域。本课程作业只涉及建图与导航的部署。

## 快速开始

在安装了 ROS 2 Jazzy 的 Ubuntu 24.04 上，从仓库根目录构建并启动仿真。

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash

ros2 launch race_bringup sim_ros2_control.launch.py
~~~

每个新终端都要加载 ROS 2 和工作区环境。切换演示前，先停止当前仿真。

## 模型与场景

在 Gazebo Harmonic 中仿真三轮全向机器人、激光雷达和场地。

<p align="center">
  <a href="demo/model.mp4"><img src="demo/previews/model.gif" width="720" alt="Gazebo 中的三轮全向机器人和场地" /></a><br />
  <a href="demo/model.mp4">MP4</a>
</p>

## SLAM 建图

用键盘驾驶，SLAM Toolbox 根据激光雷达扫描建图。

<p align="center">
  <a href="demo/slam.mp4"><img src="demo/previews/slam.gif" width="720" alt="键盘控制终端和 RViz 中逐步扩展的地图" /></a><br />
  <a href="demo/slam.mp4">MP4</a> ·
  <a href="slam/race_slam/maps/keyboard_map.yaml">地图 YAML</a> ·
  <a href="slam/race_slam/maps/keyboard_map.pgm">PGM</a>
</p>

### 运行键盘建图

在两个终端分别启动 SLAM Toolbox 和键盘控制。

~~~bash
ros2 launch race_slam mapping.launch.py
~~~

~~~bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
~~~

用 `i`、`,` 前进和后退，用 `Shift+J`、`Shift+L` 横移。按 `k` 停车，再从另一个终端保存地图。

~~~bash
ros2 run nav2_map_server map_saver_cli -f ~/keyboard_map --fmt pgm \
  --ros-args -p use_sim_time:=true
~~~

## Nav2 导航

A\* 规划路径，D\* Lite 重规划，机器人绕过途中新增的障碍并到达原目标。

<table align="center">
  <thead>
    <tr>
      <th>A*</th>
      <th>D* Lite</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center">
        <a href="demo/astar.mp4"><img src="demo/previews/astar.gif" width="334" alt="机器人跟踪 A* 规划的路径" /></a><br />
        <a href="demo/astar.mp4">A* 完整录像（MP4）</a>
      </td>
      <td align="center">
        <a href="demo/dstar-lite.mp4"><img src="demo/previews/dstar-lite.gif" width="334" alt="D* Lite 重规划后，机器人绕过新增障碍" /></a><br />
        <a href="demo/dstar-lite.mp4">D* Lite 完整录像（MP4）</a>
      </td>
    </tr>
  </tbody>
</table>

<p align="center">
  <a href="demo/terminal.png"><img src="demo/terminal.png" width="720" alt="终端中的 D* Lite 绕障和到达记录" /></a>
</p>

### 运行规划器

选一种规划器启动。两者都加载仓库中[已保存的导航地图](slam/race_slam/maps/race_map.yaml)。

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
