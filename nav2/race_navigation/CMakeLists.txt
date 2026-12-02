cmake_minimum_required(VERSION 3.8)
project(race_navigation)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config launch rviz DESTINATION share/${PROJECT_NAME})
install(PROGRAMS scripts/nav2_example.py DESTINATION lib/${PROJECT_NAME} RENAME nav2_example)

ament_package()
