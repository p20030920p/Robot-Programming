# Robot Programming

English | [中文](README.zh-CN.md)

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

## Nav2 navigation

A\* plans a path, and D\* Lite replans around an obstacle added mid-run to reach the same goal.

<p align="center">
  <a href="demo/astar.mp4"><img src="demo/previews/astar.gif" width="720" alt="The robot following the A* plan" /></a><br />
  <a href="demo/astar.mp4">A* (MP4)</a>
</p>

<p align="center">
  <a href="demo/dstar-lite.mp4"><img src="demo/previews/dstar-lite.gif" width="720" alt="A box appears in Gazebo and the blue RViz path bends around it" /></a><br />
  <a href="demo/dstar-lite.mp4">D* Lite (MP4)</a>
</p>

<p align="center">
  <a href="demo/terminal.png"><img src="demo/terminal.png" width="720" alt="D* Lite replanning and arrival in the terminal" /></a>
</p>

<details>
<summary>Quick start</summary>

Build from the repository root on Ubuntu 24.04 with ROS 2 Jazzy installed.

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
~~~

**Start the simulation**

~~~bash
ros2 launch race_bringup sim_ros2_control.launch.py
~~~

**Map with the keyboard**

Start SLAM Toolbox, then run `teleop_twist_keyboard` in another terminal with ROS 2 and the workspace sourced. Use `i` and `,` to move forward and backward and `Shift+J` and `Shift+L` to strafe. Press `k` to stop, then save from a separate sourced terminal.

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

**Run Nav2**

Stop the mapping launch and select one planner. Both launch commands load the [saved map](slam/race_slam/maps/race_map.yaml).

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

</details>
