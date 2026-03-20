#!/bin/bash
source /opt/ros/humble/setup.bash
export TURTLEBOT3_MODEL=burger
echo "🌍 Iniciando Gazebo con Turtlebot 3..."
ros2 launch /workspace/src/turtlebot_custom.launch.py