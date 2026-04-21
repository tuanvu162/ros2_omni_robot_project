cmake_minimum_required(VERSION 3.8)
project(ros_gki)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_COMPILER_IS_CLANG)
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# 1. Tìm các package phụ thuộc
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)
find_package(rcutils REQUIRED)

# 2. Khai báo file thực thi (Executable)
# Nó sẽ tìm file auto_arm.cpp trong thư mục src Vũ vừa tạo
add_executable(auto_arm src/auto_arm.cpp)

# 3. Liên kết các thư viện vào file thực thi
ament_target_dependencies(auto_arm
  rclcpp
  geometry_msgs
  moveit_ros_planning_interface
  rcutils
)

# 4. Cài đặt (Install) các thư mục tài nguyên (URDF, Meshes,...)
install(
  DIRECTORY urdf meshes launch config
  DESTINATION share/${PROJECT_NAME}
)

# 5. Cài đặt file thực thi vào thư mục lib để có thể chạy bằng lệnh ros2 run
install(TARGETS
  auto_arm
  DESTINATION lib/${PROJECT_NAME}
)

# Kết thúc file
ament_package()