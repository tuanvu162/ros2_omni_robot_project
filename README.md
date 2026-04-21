#  Robot Omni 3 Bánh và Tay Máy


## Hướng dẫn cài đặt

### 1. Tạo Workspace và Src
```bash
mkdir -p ~/ros_gki_ws/src
cd ~/ros_gki_ws/src
```
### 2. Clone package:
```bash
git clone https://github.com/tuanvu162/ros2_omni_robot_project.git
```
### 3. Cấp quyền thực thi cho file:
```bash
chmod +x ~/ros_gki_ws/src/ros_gki/src/auto_arm.cpp
```
### 4. Build package:
```bash
cd ~/ros_gki_ws
colcon build --packages-select ros_gki --symlink-install
```
### 5. Source môi trường:
``` bash
source install/setup.bash
```
### 6. Chạy file launch:
```bash
ros2 launch ros_gki full_system.launch.py
```
