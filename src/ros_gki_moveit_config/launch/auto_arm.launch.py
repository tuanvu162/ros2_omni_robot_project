from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder

def generate_launch_description():
    # Load toàn bộ thông số động học của robot
    moveit_config = MoveItConfigsBuilder("ros_gki", package_name="ros_gki_moveit_config").to_moveit_configs()

    # Chạy node C++ auto_arm
    auto_arm_node = Node(
        package="ros_gki",
        executable="auto_arm",
        output="screen",
        parameters=[
            moveit_config.robot_description,
            moveit_config.robot_description_semantic,
            moveit_config.robot_description_kinematics,
            {'use_sim_time': True} # Ép dùng giờ Gazebo
        ],
    )

    return LaunchDescription([auto_arm_node])