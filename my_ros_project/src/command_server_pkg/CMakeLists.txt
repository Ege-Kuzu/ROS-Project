cmake_minimum_required(VERSION 3.8)
project(command_server_pkg)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# Servis dosyasini derle
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/ComputeCommand.srv"
)

# Python kodunu calistirilabilir olarak yukle
install(PROGRAMS
  command_server_pkg/command_server.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME command_server
)

ament_package()