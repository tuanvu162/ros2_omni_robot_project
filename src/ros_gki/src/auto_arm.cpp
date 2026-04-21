#include <rclcpp/rclcpp.hpp>
#include <moveit/move_group_interface/move_group_interface.h>
#include <geometry_msgs/msg/twist.hpp>
#include <termios.h>
#include <unistd.h>
#include <thread>
#include <iostream>
#include <vector>
#include <rcutils/logging.h>

// Hàm đọc phím trực tiếp không cần Enter
int getch() {
    static struct termios oldt, newt;
    tcgetattr(STDIN_FILENO, &oldt);
    newt = oldt;
    newt.c_lflag &= ~(ICANON | ECHO);
    tcsetattr(STDIN_FILENO, TCSANOW, &newt);
    int ch = getchar();
    tcsetattr(STDIN_FILENO, TCSANOW, &oldt);
    return ch;
}

int main(int argc, char * argv[]) {
    rclcpp::init(argc, argv);
    
    // Tắt log rác MoveIt để giao diện sạch sẽ
    auto ret1 = rcutils_logging_set_logger_level("moveit_ros_planning_interface", RCUTILS_LOG_SEVERITY_WARN); (void)ret1;
    auto ret2 = rcutils_logging_set_logger_level("moveit_ros_common.moveit_cpp", RCUTILS_LOG_SEVERITY_WARN); (void)ret2;
    auto ret3 = rcutils_logging_set_logger_level("move_group_interface", RCUTILS_LOG_SEVERITY_WARN); (void)ret3;

    auto node = rclcpp::Node::make_shared("teleop_omni_ultimate_node");
    node->set_parameter(rclcpp::Parameter("use_sim_time", true));

    rclcpp::executors::MultiThreadedExecutor executor;
    executor.add_node(node);
    std::thread([&executor]() { executor.spin(); }).detach();

    moveit::planning_interface::MoveGroupInterface arm_group(node, "arm");
    moveit::planning_interface::MoveGroupInterface gripper_group(node, "gripper");
    
    arm_group.setMaxVelocityScalingFactor(1.0);
    arm_group.setMaxAccelerationScalingFactor(1.0);

    auto vel_pub = node->create_publisher<geometry_msgs::msg::Twist>("/cmd_vel", 10);
    
    double j1 = 0.0, j2 = 0.0, g_val = 0.0;
    double arm_step = 0.05, grip_step = 0.002;
    double linear_speed = 0.6;   // Tốc độ tiến lùi
    double angular_speed = 1.2;  // Tốc độ xoay tròn (Radian/s)

    while (rclcpp::ok()) {
        std::system("clear"); 

        std::cout << "\n";
        std::cout << "              LÊ MINH TUẤN VŨ - 23020778 \n";
        std::cout << "\n";
        std::cout << "      BẢNG ĐIỀU KHIỂN ROBOT OMNI 3 BÁNH - ROS GIỮA KÌ\n";
        std::cout << "\n";
        std::cout << " [TRẠNG THÁI KHỚP]\n";
        std::cout << "   - Khớp 1: " << j1 << " | Khớp 2: " << j2 << " | Tay gắp: " << g_val << "\n";
        std::cout << "\n";
        std::cout << " [ĐIỀU KHIỂN XE - CHẾ ĐỘ XOAY]\n";
        std::cout << "   W / S   : Tiến / Lùi\n";
        std::cout << "   A / D   : Xoay trái  /  Xoay phải (Spin)\n";
        std::cout << "   SPACE   : Dừng xe khẩn cấp\n";
        std::cout << "\n";
        std::cout << " [ĐIỀU KHIỂN TAY & NGÀM]\n";
        std::cout << "   I / K   : Khớp 1 | J / L : Khớp 2 | Q / E : Mở / Đóng Tay gắp\n";
        std::cout << "   ESC     : Thoát\n";
        std::cout << "\n";
        std::cout << " >> Nhấn phím để điều khiển... " << std::flush;

        int c = getch();
        if (c == 27) break;

        bool move_arm = false, move_grip = false, move_base = false;
        geometry_msgs::msg::Twist twist_cmd;

        // 1. Điều khiển xe (Update: A/D dùng angular.z)
        if (c == 'w' || c == 'W')      { twist_cmd.linear.x = linear_speed; move_base = true; }
        else if (c == 's' || c == 'S') { twist_cmd.linear.x = -linear_speed; move_base = true; }
        else if (c == 'a' || c == 'A') { twist_cmd.angular.z = angular_speed; move_base = true; }
        else if (c == 'd' || c == 'D') { twist_cmd.angular.z = -angular_speed; move_base = true; }
        else if (c == ' ')             { twist_cmd.linear.x = 0.0; twist_cmd.angular.z = 0.0; move_base = true; }

        // 2. Điều khiển tay máy (I, K, J, L)
        else if (c == 'i' || c == 'I') { j1 += arm_step; move_arm = true; }
        else if (c == 'k' || c == 'K') { j1 -= arm_step; move_arm = true; }
        else if (c == 'j' || c == 'J') { j2 += arm_step; move_arm = true; }
        else if (c == 'l' || c == 'L') { j2 -= arm_step; move_arm = true; }
        
        // 3. Điều khiển ngàm (Q, E)
        else if (c == 'q' || c == 'Q') { g_val -= grip_step; move_grip = true; }
        else if (c == 'e' || c == 'E') { g_val += grip_step; move_grip = true; }

        // LẮP PHANH (Giới hạn phần mềm khớp với URDF)
        if (j1 < -1.7) { 
            j1 = -1.7; 
        } 
        if (j1 > 0.5) { 
            j1 = 0.5;  
        }
        if (j2 < -2.0) { 
            j2 = -2.0; 
        } 
        if (j2 > 0.42) { 
            j2 = 0.42; 
        }
        if (g_val < -0.01) { 
            g_val = -0.01;  
        } 
        if (g_val > 0.0145) { 
            g_val = 0.0145; 
        }
        if (move_arm) {
            arm_group.setJointValueTarget(std::vector<double>{j1, j2});
            arm_group.asyncMove();
        }
        if (move_grip) {
            gripper_group.setJointValueTarget(std::vector<double>{g_val, g_val});
            gripper_group.asyncMove();
        }
        if (move_base) {
            vel_pub->publish(twist_cmd);
        }
    }
    rclcpp::shutdown();
    return 0;
}