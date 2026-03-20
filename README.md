#### Crear imagen

docker build -t ros2-agent .

#### Terminal 1

docker compose up sistema

#### Terminal 2

docker exec -it ros2_sistema bash -c "source /opt/ros/humble/setup.bash && python3 -u /workspace/src/robot_sim.py"

#### Terminal 3

docker exec -it ros2_sistema bash -c "source /opt/ros/humble/setup.bash && python3 -u /workspace/src/agent.py"
