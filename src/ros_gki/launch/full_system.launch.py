import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node # THÊM DÒNG NÀY

def generate_launch_description():
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            FindPackageShare('ros_gki'), '/launch/gazebo.launch.py'
        ])
    )

    """ Lệnh "đẻ" khối hộp vào tọa độ x=0.25 (ngay trước mặt robot)
    spawn_box = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'target_box', '-file', os.path.join(FindPackageShare('ros_gki').find('ros_gki'), 'urdf', 'box.urdf'), '-x', '0.22', '-y', '0.0', '-z', '0.15'],
        output='screen'
    )
"""
    move_group_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([FindPackageShare('ros_gki_moveit_config'), '/launch/move_group.launch.py']),
        launch_arguments={'use_sim_time': 'true'}.items()
    )
    
    rviz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([FindPackageShare('ros_gki_moveit_config'), '/launch/moveit_rviz.launch.py']),
        launch_arguments={'use_sim_time': 'true'}.items()
    )
    teleop_node = Node(
        package='ros_gki',
        executable='auto_arm',
        name='teleop_ultimate_node',
        output='screen',
        # Dòng phép thuật: Ép ROS 2 phải mở một cửa sổ Terminal mới tinh cho Node này
        prefix=['gnome-terminal -- '],
    )

    """auto_arm_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([FindPackageShare('ros_gki_moveit_config'), '/launch/auto_arm.launch.py'])
    )"""

    return LaunchDescription([
        gazebo_launch,
        #TimerAction(period=2.0, actions=[spawn_box]), # Thả hộp sau khi bật Gazebo 2s
        TimerAction(period=5.0, actions=[move_group_launch, rviz_launch]),
        teleop_node,
        #TimerAction(period=15.0, actions=[auto_arm_launch])
    ])
