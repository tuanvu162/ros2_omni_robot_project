#  Robot Omni 3 Bánh và Tay Máy


## Hướng dẫn cài đặt

### 1. Cài đặt các gói MoveIt và cập nhật hệ thống
```bash
sudo apt update
sudo apt install ros-humble-moveit-configs-utils ros-humble-moveit-ros-move-group
```
### 2. Tạo Workspace
```Bash
mkdir -p ~/ros_gki_ws
cd ~/ros_gki_ws
```
### 3. Clone package:
```bash
git clone https://github.com/tuanvu162/ros2_omni_robot_project.git
```
### 4. Chuyển thư mục src ra ngoài workspace và dọn dẹp
```Bash
mv ~/ros_gki_ws/ros2_omni_robot_project/src ~/ros_gki_ws
rm -rf ros2_omni_robot_project
```
### 5. Build package
```bash
cd ~/ros_gki_ws
colcon build
source install/setup.bash
```
### 6. Chạy file launch
```bash
ros2 launch ros_gki full_system.launch.py
```
