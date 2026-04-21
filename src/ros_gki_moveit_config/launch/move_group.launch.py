from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_move_group_launch
from launch import LaunchDescription
from launch_ros.actions import SetParameter

def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("ros_gki", package_name="ros_gki_moveit_config").to_moveit_configs()
    
    # Tạo một kịch bản khởi động mới
    ld = LaunchDescription()
    
    # THUỐC ĐẶC TRỊ: Ép toàn bộ các node sinh ra từ file này PHẢI dùng Sim Time
    ld.add_action(SetParameter(name='use_sim_time', value=True))
    
    # Nạp cấu hình move_group mặc định vào sau liều thuốc
    move_group_ld = generate_move_group_launch(moveit_config)
    for entity in move_group_ld.entities:
        ld.add_action(entity)
        
    return ld