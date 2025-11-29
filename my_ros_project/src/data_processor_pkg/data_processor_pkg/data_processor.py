import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class DataProcessor(Node):
    def __init__(self):
        super().__init__('data_processor')
        
        # Abone ol (Subscriber)
        self.subscription = self.create_subscription(
            Float32,
            '/sensor_value',
            self.listener_callback,
            10)
        self.subscription 

        # Yayinla (Publisher)
        self.publisher_ = self.create_publisher(Float32, '/processed_value', 10)
        
        self.get_logger().info('Data Processor Node Started.')

    def listener_callback(self, msg):
        # Gelen veriyi al
        original_value = msg.data
        
        # Islem: 2 ile carp (Odevde istenen ornek islem)
        processed_data = original_value * 2.0
        
        # Yeni mesaji hazirla ve gonder
        new_msg = Float32()
        new_msg.data = processed_data
        
        self.publisher_.publish(new_msg)
        self.get_logger().info(f'Received: {original_value:.2f}, Published: {processed_data:.2f}')

def main(args=None):
    rclpy.init(args=args)
    data_processor = DataProcessor()
    try:
        rclpy.spin(data_processor)
    except KeyboardInterrupt:
        pass
    finally:
        data_processor.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()