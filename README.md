# Robot Programming

ROS 2 Jazzy 和 Gazebo Harmonic 中的三轮全向机器人，使用 SLAM Toolbox 建图并用 Nav2 导航。

## 录像

| 文件 | 内容 |
| --- | --- |
| [模型和场景](demo/model.mp4) | Gazebo 中的雷达与相机底座、机器人和场地。终端显示激光雷达消息。 |
| [SLAM 建图](demo/slam.mp4) | 机器人驶过场地，RViz 中的地图逐步扩展，最后在终端保存地图。 |
| [A\* 导航](demo/astar.mp4) | 从已保存地图开始，使用 A* 规划并驶向目标。 |
| [D\* Lite 导航](demo/dstar-lite.mp4) | 在同一地图上使用原仓库的 D* Lite 实现规划并驶向同一目标。 |

[命令行页面](demo/terminal.png)记录了 D* Lite 的参数、路径和到达结果。

## 运行

在仓库根目录构建。

~~~bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths model slam nav2 --ignore-src -r -y
colcon build --base-paths model slam nav2 --symlink-install
source install/setup.bash
~~~

### 模型

~~~bash
ros2 launch race_bringup sim_ros2_control.launch.py
~~~

### SLAM 建图

启动建图后，在另一个已加载 ROS 环境的终端运行键盘控制。探索场地后保存地图。

~~~bash
ros2 launch race_slam mapping.launch.py
~~~

~~~bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros2 run nav2_map_server map_saver_cli -f ~/robot_programming_map --fmt pgm \
  --ros-args -p use_sim_time:=true
~~~

### Nav2 导航

退出建图后，每次启动选择一个规划器。导航会加载仓库已有的 [地图](slam/race_slam/maps/race_map.yaml)。

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=astar
~~~

~~~bash
ros2 launch race_navigation localization_navigation.launch.py planner:=d_star_lite
~~~

在另一个已加载 ROS 环境的终端查看当前规划器并运行导航示例。

~~~bash
ros2 param get /planner_server GridBased.algorithm
ros2 run race_navigation nav2_example
~~~
