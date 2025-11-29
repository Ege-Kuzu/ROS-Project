from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # 1. Sensor Publisher Node
        Node(
            package='sensor_publisher_pkg',
            executable='sensor_publisher',
            name='sensor_publisher'
        ),
        
        # 2. Data Processor Node
        Node(
            package='data_processor_pkg',
            executable='data_processor',
            name='data_processor'
        ),
        
        # 3. Command Server Node
        Node(
            package='command_server_pkg',
            executable='command_server',
            name='command_server'
        ),
    ])