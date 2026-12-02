from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    sim_launch = PathJoinSubstitution([
        FindPackageShare('race_bringup'),
        'launch',
        'sim_ros2_control.launch.py',
    ])
    slam_launch = PathJoinSubstitution([FindPackageShare('slam_toolbox'), 'launch', 'online_sync_launch.py'])
    slam_params = PathJoinSubstitution([FindPackageShare('race_slam'), 'config', 'slam_toolbox.yaml'])
    rviz_config = PathJoinSubstitution([FindPackageShare('race_slam'), 'rviz', 'mapping.rviz'])

    return LaunchDescription([
        DeclareLaunchArgument('headless', default_value='false'),
        DeclareLaunchArgument('mapping_rviz', default_value='true'),
        DeclareLaunchArgument('render_engine', default_value='ogre2'),
        DeclareLaunchArgument('use_sim_time', default_value='true'),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(sim_launch),
            launch_arguments={
                'headless': LaunchConfiguration('headless'),
                'render_engine': LaunchConfiguration('render_engine'),
                # RViz starts separately below, after the simulation TF tree and
                # SLAM lifecycle node are active. This avoids startup-only stale
                # timestamp / empty-map errors in its message filters.
                'rviz': 'false',
                'use_sim_time': LaunchConfiguration('use_sim_time'),
            }.items(),
        ),
        TimerAction(
            # The ros2_control controller and cmd_vel adapter are started at
            # 9 s and 10 s by sim_ros2_control.launch.py. Start SLAM after
            # those components have had time to publish odom -> base_footprint.
            period=12.0,
            actions=[
                IncludeLaunchDescription(
                    PythonLaunchDescriptionSource(slam_launch),
                    launch_arguments={
                        'use_sim_time': LaunchConfiguration('use_sim_time'),
                        'slam_params_file': slam_params,
                        'use_lifecycle_manager': 'true',
                    }.items(),
                ),
                Node(
                    package='nav2_lifecycle_manager',
                    executable='lifecycle_manager',
                    name='lifecycle_manager_slam',
                    output='screen',
                    parameters=[{'autostart': True, 'node_names': ['slam_toolbox']}],
                ),
            ],
        ),
        TimerAction(
            period=15.0,
            actions=[Node(
                package='race_bringup',
                executable='rviz_compat',
                name='rviz2',
                output='screen',
                arguments=['-d', rviz_config],
                parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
                condition=IfCondition(LaunchConfiguration('mapping_rviz')),
            )],
        ),
    ])
