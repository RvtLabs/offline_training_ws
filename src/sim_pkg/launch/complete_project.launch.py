from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    pkg_share = get_package_share_directory('sim_pkg')

    gazebo_launch = os.path.join(
        get_package_share_directory('gazebo_ros'),
        'launch',
        'gazebo.launch.py'
    )

    world_file = os.path.join(
        pkg_share, 'worlds', 'custom_env.world'
    )

    robot_file = os.path.join(
        pkg_share, 'urdf', 'simple_robot.urdf'
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gazebo_launch),
        launch_arguments={'world': world_file}.items()
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'simple_robot',
            '-file', robot_file,
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.1'
        ],
        output='screen'
    )

    obstacle_controller = Node(
        package='sim_pkg',
        executable='obstacle_stop',
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        spawn_robot,
        obstacle_controller
    ])
