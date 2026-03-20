import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, RegisterEventHandler, TimerAction
from launch.event_handlers import OnProcessStart
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    turtlebot3_gazebo = get_package_share_directory('turtlebot3_gazebo')

    # Mundo vacío plano — más liviano y rápido
    world = os.path.join(
        turtlebot3_gazebo, 'worlds', 'empty_worlds', 'waffle.world'
    )

    model_sdf = os.path.join(
        turtlebot3_gazebo, 'models', 'turtlebot3_burger', 'model.sdf'
    )

    urdf_file = os.path.join(
        turtlebot3_gazebo, 'urdf', 'turtlebot3_burger.urdf'
    )

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    gzserver = ExecuteProcess(
        cmd=['gzserver', '--verbose',
             '-s', 'libgazebo_ros_init.so',
             '-s', 'libgazebo_ros_factory.so',
             world],
        output='screen'
    )

    return LaunchDescription([
        gzserver,

        ExecuteProcess(
            cmd=['gzclient'],
            output='screen'
        ),

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            output='screen'
        ),

        # Spawn cuando gzserver arranca — coordenadas (0, 0, 0)
        RegisterEventHandler(
            OnProcessStart(
                target_action=gzserver,
                on_start=[
                    TimerAction(
                        period=5.0,
                        actions=[
                            ExecuteProcess(
                                cmd=[
                                    'ros2', 'run', 'gazebo_ros', 'spawn_entity.py',
                                    '-entity', 'burger',
                                    '-file', model_sdf,
                                    '-x', '0.0', '-y', '0.0', '-z', '0.01'
                                ],
                                output='screen'
                            )
                        ]
                    )
                ]
            )
        ),
    ])