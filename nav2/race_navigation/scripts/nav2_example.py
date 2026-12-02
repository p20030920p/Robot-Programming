#!/usr/bin/env python3
"""Run the Nav2 Simple Commander example on the course robot and saved map."""

import math
import time

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from rclpy.parameter import Parameter


def map_pose(navigator, x, y, yaw):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)
    return pose


def main():
    rclpy.init()
    navigator = BasicNavigator()
    navigator.set_parameters([Parameter('use_sim_time', value=True)])
    try:
        start = map_pose(navigator, 8.0727, 7.5312, -math.pi / 2)
        navigator.setInitialPose(start)
        navigator.waitUntilNav2Active()

        goal = map_pose(navigator, 6.2, -1.8, -math.pi / 2)
        for planner_id in ('AStar', 'Dijkstra', 'GridBased'):
            path = navigator.getPath(start, goal, planner_id=planner_id)
            if path is None or len(path.poses) < 2:
                raise RuntimeError(f'{planner_id} did not return a usable path.')
            points = [pose.pose.position for pose in path.poses]
            endpoint_error = math.hypot(
                points[-1].x - goal.pose.position.x, points[-1].y - goal.pose.position.y
            )
            if endpoint_error > 0.30:
                raise RuntimeError(f'{planner_id} missed the goal by {endpoint_error:.2f} m.')
            length = sum(math.hypot(b.x - a.x, b.y - a.y) for a, b in zip(points, points[1:]))
            print(f'{planner_id}: {len(points)} poses along {length:.2f} m', flush=True)

        if not navigator.goToPose(goal):
            raise RuntimeError('Nav2 rejected the NavigateToPose goal.')
        deadline = time.monotonic() + 120
        while not navigator.isTaskComplete():
            if time.monotonic() >= deadline:
                navigator.cancelTask()
                raise RuntimeError('Nav2 did not reach the goal within 120 seconds.')

        if navigator.getResult() != TaskResult.SUCCEEDED:
            raise RuntimeError(f'NavigateToPose finished with {navigator.getResult()}.')
        print('NavigateToPose: SUCCEEDED', flush=True)
    finally:
        navigator.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
