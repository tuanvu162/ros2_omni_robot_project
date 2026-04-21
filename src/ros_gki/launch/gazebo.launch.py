import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    package_name = 'ros_gki'
    pkg_path = get_package_share_directory(package_name)
    set_gazebo_model_path = SetEnvironmentVariable(
        name='GAZEBO_MODEL_PATH',
        value=os.path.join(pkg_path, '..')
    )
    urdf_file = os.path.join(pkg_path, 'urdf', 'ros_gki.SLDASM.urdf')

    # Đọc file URDF
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    # 1. Khởi động thế giới Gazebo (Empty World)
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
    )

    # 2. Bật Robot State Publisher (Bắt buộc phải có use_sim_time=True khi dùng Gazebo)
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_desc, 
            'use_sim_time': True,
            'publish_frequency': 100.0
        }]
    )

    # 3. Lệnh "triệu hồi" (Spawn) robot vào tọa độ 0,0,0
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'omni_robot_vu'],
        output='screen'
    )
    # Khai báo Node RViz2 (Nhớ để use_sim_time: True)
    """rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )"""
    # KHỞI ĐỘNG CÁC CONTROLLERS
    load_joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
    )

    load_arm_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["arm_controller"],
    )

    load_gripper_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["gripper_controller"],
    )

    return LaunchDescription([
        set_gazebo_model_path,
        gazebo,
        node_robot_state_publisher,
        spawn_entity,
        # rviz_node,
        load_joint_state_broadcaster,
        load_arm_controller,
        load_gripper_controller,
    ])