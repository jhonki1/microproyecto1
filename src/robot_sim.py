import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotSimulador(Node):
    def __init__(self):
        super().__init__('robot_simulador')
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.listener_callback,
            10
        )
        print("🤖 Robot simulador iniciado, esperando comandos...")
        print("=" * 40)

    def listener_callback(self, msg):
        linear = msg.linear.x
        angular = msg.angular.z

        # Interpreta el movimiento en lenguaje humano
        if linear > 0:
            accion = f"⬆️  Avanzando"
        elif linear < 0:
            accion = f"⬇️  Retrocediendo"
        elif angular > 0:
            accion = f"↺  Girando izquierda"
        elif angular < 0:
            accion = f"↻  Girando derecha"
        elif linear == 0 and angular == 0:
            accion = f"⏹️  Detenido"
        else:
            accion = "🔄 Movimiento combinado"

        print(f"{accion} | linear.x={linear:.2f}  angular.z={angular:.2f}")

def main():
    rclpy.init()
    nodo = RobotSimulador()
    rclpy.spin(nodo)
    nodo.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()