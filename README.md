# Robot Programming

English | [中文](README.zh-CN.md)

A three-wheel omnidirectional robot in ROS 2 Jazzy and Gazebo Harmonic. It builds maps with SLAM Toolbox and navigates with Nav2 using A* or D* Lite.

## D* Lite replanning

The robot heads toward the original goal at `(6.20, -1.80)` in the map frame. At 49.4% of the 10.14 m route, a red box is inserted directly on the original path. LiDAR scans mark it in the costmap, and the D* Lite planner finds a way around it while the same goal stays active.

<p align="center">
  <a href="demo/dstar-lite.mp4"><img src="demo/previews/dstar-lite.gif" width="820" alt="A box appears in Gazebo and the blue RViz path bends around it" /></a>
</p>

[Full D* Lite recording (MP4)](demo/dstar-lite.mp4)

The terminal shows the insertion, the new path around the box, and `NavigateToPose: SUCCEEDED`.

<p align="center">
  <a href="demo/terminal.png"><img src="demo/terminal.png" width="820" alt="D* Lite replanning and arrival in the terminal" /></a>
</p>

## Other recordings

| Demo | Preview | Full recording |
| --- | --- | --- |
| Model and arena | ![Omnidirectional robot and arena in Gazebo](demo/previews/model.gif) | [MP4](demo/model.mp4) |
| Keyboard SLAM mapping | ![The keyboard terminal and the live occupancy grid in RViz](demo/previews/slam.gif) | [MP4](demo/slam.mp4) |
| A* navigation | ![The robot following the A* plan](demo/previews/astar.gif) | [MP4](demo/astar.mp4) |

## Run

Build from the repository root on Ubuntu 24.04 with ROS 2 Jazzy installed.

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
~~~

### Model

~~~bash
ros2 launch race_bringup sim_ros2_control.launch.py
~~~

### SLAM mapping

Start SLAM Toolbox, then run `teleop_twist_keyboard` in another terminal with ROS 2 and the workspace sourced. Use `i` and `,` to move forward and backward and `Shift+J` and `Shift+L` to strafe. Press `k` to stop, then save from a separate sourced terminal.

Download the occupancy grid from the keyboard recording. [Map YAML](slam/race_slam/maps/keyboard_map.yaml) · [Occupancy grid PGM](slam/race_slam/maps/keyboard_map.pgm)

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

### Nav2 navigation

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
