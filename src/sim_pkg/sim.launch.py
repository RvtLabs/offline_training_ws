import os

from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    package_dir = get_package_share_directory('sim_pkg')

    world_file = os.path.join(
        package_dir,
        'worlds',
        'custom_env.world'
    )

    urdf_file = os.path.join(
        package_dir,
        'urdf',
        'simple_robot.urdf'
    )

    with open(urdf_file, 'r') as file:
        robot_description = file.read()

    gazebo = ExecuteProcess(
        cmd=['gazebo', '--verbose', world_file],
        output='screen'
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'simple_robot',
            '-file', urdf_file,
            '-x', '0',
            '-y', '0',
            '-z', '0.2'
        ],
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        spawn_robot
    ])
