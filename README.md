# Robot Programming

English | [中文](README.zh-CN.md)

An omnidirectional robot simulation with keyboard-driven SLAM and Nav2.

## Background

This arena is based on a small robotics competition from my undergraduate years. The full task was to map the arena, navigate to a goal, detect a green marker on the wall, and drive precisely into a designated area. This course project covers only the mapping and navigation setup.

## Quick start

On Ubuntu 24.04 with ROS 2 Jazzy, build and launch from the repository root.

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash

ros2 launch race_bringup sim_ros2_control.launch.py
~~~

Source ROS 2 and the workspace in each new terminal. Stop the current simulation before starting a different launch.

## Model and arena

Three-wheel omnidirectional robot, LiDAR, and arena in Gazebo Harmonic.

<p align="center">
  <a href="demo/model.mp4"><img src="demo/previews/model.gif" width="720" alt="Omnidirectional robot and arena in Gazebo" /></a><br />
  <a href="demo/model.mp4">MP4</a>
</p>

## SLAM mapping

Drive by keyboard while SLAM Toolbox builds a map from LiDAR scans.

<p align="center">
  <a href="demo/slam.mp4"><img src="demo/previews/slam.gif" width="720" alt="The keyboard terminal and the live occupancy grid in RViz" /></a><br />
  <a href="demo/slam.mp4">MP4</a> ·
  <a href="slam/race_slam/maps/keyboard_map.yaml">Map YAML</a> ·
  <a href="slam/race_slam/maps/keyboard_map.pgm">PGM</a>
</p>

### Run keyboard mapping

Start SLAM Toolbox and keyboard control in separate terminals.

~~~bash
ros2 launch race_slam mapping.launch.py
~~~

~~~bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
~~~

Use `i` and `,` for forward and reverse, and `Shift+J` and `Shift+L` to strafe. Press `k` to stop, then save from another terminal.

~~~bash
ros2 run nav2_map_server map_saver_cli -f ~/keyboard_map --fmt pgm \
  --ros-args -p use_sim_time:=true
~~~

## Nav2 navigation

A\* plans a path, and D\* Lite replans around an obstacle added mid-run to reach the same goal.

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
        <a href="demo/astar.mp4"><img src="demo/previews/astar.gif" width="334" alt="The robot following the A* plan" /></a><br />
        <a href="demo/astar.mp4">Full A* recording (MP4)</a>
      </td>
      <td align="center">
        <a href="demo/dstar-lite.mp4"><img src="demo/previews/dstar-lite.gif" width="334" alt="The robot detouring around a new obstacle with D* Lite" /></a><br />
        <a href="demo/dstar-lite.mp4">Full D* Lite recording (MP4)</a>
      </td>
    </tr>
  </tbody>
</table>

<p align="center">
  <a href="demo/terminal.png"><img src="demo/terminal.png" width="720" alt="D* Lite replanning and arrival in the terminal" /></a>
</p>

### Run a planner

Choose one planner. Both use the [saved navigation map](slam/race_slam/maps/race_map.yaml).

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=astar
~~~

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=d_star_lite
~~~

In another sourced terminal, check the selected planner and send the example goal.

~~~bash
ros2 param get /planner_server GridBased.algorithm
ros2 run race_navigation nav2_example
~~~
