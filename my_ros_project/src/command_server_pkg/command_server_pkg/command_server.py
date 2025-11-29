#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
# Dikkat: Ayni paketin icindeki srv klasorunden import etmeye calisiyoruz.
# Ancak Python paketlerinde (ament_python) kendi icinde srv derlemek zordur.
# Odev yapisi geregi bu sekilde istendigi icin boyle yaziyoruz.
# Eger calismazsa CMakeLists.txt kullanmak gerekebilir ama odev setup.py istemis.
from command_server_pkg.srv import ComputeCommand

class CommandServer(Node):
    def __init__(self):
        super().__init__('command_server')
        # Servisi olustur: Adi '/compute_command', Tipi: ComputeCommand
        self.srv = self.create_service(ComputeCommand, '/compute_command', self.compute_callback)
        self.get_logger().info('Command Server Ready.')

    def compute_callback(self, request, response):
        # Odev Mantigi: input > 10 ise "HIGH", degilse "LOW"
        if request.input > 10.0:
            response.output = "HIGH"
        else:
            response.output = "LOW"
            
        self.get_logger().info(f'Request: {request.input} -> Response: {response.output}')
        return response

def main(args=None):
    rclpy.init(args=args)
    node = CommandServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()