# Robot Programming

A three-wheel omnidirectional robot in Gazebo with 2D LiDAR mapping and Nav2 path planning and control. The course setup runs on ROS 2 Jazzy with Gazebo Harmonic.

[Course demo (MP4)](course-demo.mp4) · [中文](README.zh-CN.md)

The 57-second video shows the model and arena at 00:00, live SLAM at 00:04, and Nav2 at 00:34.

## Model

`model/` contains the robot URDF and meshes, the Gazebo arena and the simulation launch.

| Robot render | Arena render |
| --- | --- |
| ![Three-wheel robot rendered in Gazebo](model/images/omni-robot.png) | ![Arena rendered in Gazebo](model/images/arena.png) |

## SLAM mapping

`slam/` runs the existing SLAM Toolbox configuration with simulated `/scan` and wheel odometry. The original map used for navigation is stored as [race_map.yaml](slam/race_slam/maps/race_map.yaml) and [race_map.pgm](slam/race_slam/maps/race_map.pgm).

The demo starts a fresh map and shows new regions appearing as the robot moves. It saves a 294 × 295 grid at 0.05 m per cell. The [original mapping screenshot](slam/images/original-mapping.png) and [original saved-map screenshot](slam/images/original-map-saved.png) are included.

![Fresh mapping run in Gazebo and RViz](slam/images/mapping-run.png)

## Nav2

`nav2/` loads the saved map with AMCL and tracks the planned path with the original MPPI controller in Omni mode. The default global planner is the original Nav2 Theta* configuration (`GridBased`). The existing A* (`AStar`) and Dijkstra (`Dijkstra`) implementations are available through the same Nav2 planner server.

The example in this repository follows the Nav2 Simple Commander `example_nav_to_pose.py` workflow. It requests a path to the same goal from all three planners, checks the path endpoints, then sends the robot to the goal with `NavigateToPose`. [Simple Commander example](https://docs.nav2.org/rolling/configuration_and_development/simple_commander_api/simple_commander_api/) · [Theta* configuration](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/planners_plugins/thetastar/configuring_thetastar/) · [MPPI configuration](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/controller_plugins/mppi_controller/configuring_mppic/) · [NavFn A* and Dijkstra reference](https://docs.nav2.org/rolling/configuration_and_development/configuration_guide/planners_plugins/configuring_navfn/)

In the recorded run, A* and Dijkstra each returned a 10.14 m path, and Theta* returned a 9.61 m path. Navigation with Theta* and MPPI Omni returned SUCCEEDED.

![Navigation in Gazebo and RViz](nav2/images/navigation-run.png)

## Run

From the repository root on Ubuntu 24.04 with ROS 2 Jazzy installed, resolve dependencies and build the packages.

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
```

To inspect the robot and arena in Gazebo, launch the simulation.

```bash
ros2 launch race_bringup sim_ros2_control.launch.py
```

To build a map, stop the model-only launch and start SLAM. Run the keyboard driver in another sourced terminal and use its on-screen movement keys. Save the map from a sourced terminal after exploring the arena. [Nav2 SLAM tutorial](https://docs.nav2.org/rolling/tutorials/general_tutorials/navigation2_with_slam/navigation2_with_slam/)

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

To navigate, stop the mapping launch and start Nav2 with the original saved map. Select **Nav2 Goal** in RViz or run the example from another sourced terminal.

```bash
ros2 launch race_navigation localization_navigation.launch.py
```

```bash
ros2 run race_navigation nav2_example
```

Based on the original [Sim2Real-AlgoBench](https://github.com/p20030920p/Sim2Real-AlgoBench). [MIT license](LICENSE)
