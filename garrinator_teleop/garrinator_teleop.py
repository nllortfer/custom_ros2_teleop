import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import termios
import tty
import threading
import time

msg = """
▗▄▄▖▗▖  ▗▖    ▗▖  ▗▖▗▄▄▄▖ ▗▄▄▖ ▗▄▖ 
▐▌ ▐▌▝▚▞▘     ▐▛▚▖▐▌  █  ▐▌   ▐▌ ▐▌
▐▛▀▚▖ ▐▌      ▐▌ ▝▜▌  █  ▐▌   ▐▌ ▐▌
▐▙▄▞▘ ▐▌      ▐▌  ▐▌▗▄█▄▖▝▚▄▄▖▝▚▄▞▘
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣦⣼⣷⣦⣄⠀⢠⣶⠀⠀⠀⠀⢀⣠⠆⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣴⣿⣿⣿⣿⣿⣿⠀⣿⣿⡆⢀⡀⠀⠛⠟⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⢀⣿⣿⣇⣸⣿⣿⣶⠀⠀⠀⠀
⠀⠀⠀⢀⣠⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀
⠀⠀⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡁⠉⢻⣿⣿⣿⠀⠀⠀⠀
⠀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⢹⣿⣿⣿⣿⠈⣿⣿⣿⣷⣾⣿⣿⣿⡄⠀⠀⠀
⠀⢸⣿⣿⣿⡏⣿⣿⣿⣿⣿⡅⠸⣿⣿⣿⣿⡇⠸⣿⣿⣿⣿⡿⠉⢿⣿⣦⡄⠀
⠀⢸⣿⣿⣿⠀⢻⣿⣿⣿⣿⣧⠀⢻⣿⣿⣿⣷⠀⠻⣿⣯⣭⣴⠆⢸⡿⠋⠀⠀
⠀⠀⠈⢿⣿⡇⠈⢻⣿⣿⣿⣿⣧⡀⠙⢿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⣿⡄⠀⠙⠋⠉⠛⠋⠉⠀⠈⠻⣿⣇⠀⠀⣶⣶⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⠀⠀⢸⣿⡇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠛⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⠃⠀⠀⠛⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
This node takes keypresses from the keyboard and publishes them
as Twist messages. It works best with a UE keyboard layout.
------------------------------
Moving around:

   q    w    e
   a    ·    d
   z    s    x

For Holonomic mode (strafing), hold down the shift key:

   Q    W    E
   A    ·    D
   Z    S    X

Moving around only one step:

        i    
   j    ·    l
        k    

------------------------------
+/- : increase/decrease max speeds by 10%
>/< : increase/decrease only angular speed by 10%
------------------------------
CTRL-C to quit
"""

# Teclas para mover el robot
moveBindings = {
    "w": (1, 0, 0, 0),
    "e": (1, 0, 0, -1),
    "a": (0, 0, 0, 1),
    "d": (0, 0, 0, -1),
    "q": (1, 0, 0, 1),
    "s": (-1, 0, 0, 0),
    "x": (-1, 0, 0, 1),
    "z": (-1, 0, 0, -1),
    "E": (1, -1, 0, 0),  # Mayúsculas
    "W": (1, 0, 0, 0),  # Mayúsculas
    "A": (0, 1, 0, 0),  # Mayúsculas
    "D": (0, -1, 0, 0),  # Mayúsculas
    "Q": (1, 1, 0, 0),  # Mayúsculas
    "S": (-1, 0, 0, 0),  # Mayúsculas
    "X": (-1, -1, 0, 0),  # Mayúsculas
    "Z": (-1, 1, 0, 0),  # Mayúsculas
}

stepBindings = {
    "i": (1.0, 0.0, 0.0, 0.0),  # adelante (mismo comportamiento que w)
    "k": (-1.0, 0.0, 0.0, 0.0),  # atrás (mismo comportamiento que s)
    "j": (0.0, 1.0, 0.0, 0.0),  # izquierda (mismo comportamiento que a)
    "l": (0.0, -1.0, 0.0, 0.0),  # derecha (mismo comportamiento que d)
}


# Teclas para modificar la velocidad
speedBindings = {
    "+": (1.1, 1.1),
    "-": (0.9, 0.9),
    ">": (1, 1.1),
    "<": (1, 0.9),
}


def getKey(settings):
    if sys.platform == "win32":
        # getwch() returns a string on Windows
        key = msvcrt.getwch()
    else:
        tty.setraw(sys.stdin.fileno())
        # sys.stdin.read() returns a string on Linux
        key = sys.stdin.read(1)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


def saveTerminalSettings():
    if sys.platform == "win32":
        return None
    return termios.tcgetattr(sys.stdin)


def restore_terminal():
    """Restaurar el terminal al modo normal después de la interrupción"""
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)


def vels(speed, turn):
    return "currently:\tspeed %s\tturn %s " % (speed, turn)


class TeleopTwistKeyboard(Node):
    def __init__(self):
        super().__init__("teleop_twist_keyboard")
        self.settings = saveTerminalSettings()

        self.pub = self.create_publisher(Twist, "cmd_vel", 10)
        self.speed = 0.1
        self.turn = 2.0
        self.x = 0.0
        self.y = 0.0
        self.z = 0.0
        self.th = 0.0
        self.timer_active = False

        self.twist = Twist()

        # Hilo para manejar la entrada de teclado
        self.spinner = threading.Thread(target=self.handle_key_input)
        self.spinner.daemon = True  # Esto permite que el hilo se termine cuando el programa principal termine
        self.spinner.start()

        # Temporizador para publicar velocidad a 10Hz
        self.timer = self.create_timer(0.1, self.publish_velocity)

    def publish_velocity(self):
        # Publicar la velocidad solo cuando el temporizador está activo
        if self.timer_active:
            self.twist.linear.x = self.x * self.speed
            self.twist.linear.y = self.y * self.speed
            self.twist.linear.z = self.z * self.speed
            self.twist.angular.x = 0.0
            self.twist.angular.y = 0.0
            self.twist.angular.z = self.th * self.turn
            self.pub.publish(self.twist)

    def handle_key_input(self):
        print(msg)
        while rclpy.ok():
            key = getKey(self.settings)

            # Movimientos continuos con teclas 'w', 's', 'a', 'd'
            if key in moveBindings:
                self.x = float(moveBindings[key][0])
                self.y = float(moveBindings[key][1])
                self.z = float(moveBindings[key][2])
                self.th = float(moveBindings[key][3])
                self.timer_active = (
                    True  # Habilitar el temporizador para movimiento continuo
                )
                self.publish_velocity()

            # Movimientos instantáneos con teclas 'i', 'k', 'j', 'l'
            elif key in stepBindings:
                self.twist.linear.x = float(stepBindings[key][0]) * self.speed
                self.twist.linear.y = float(stepBindings[key][1]) * self.speed
                self.twist.linear.z = float(stepBindings[key][2]) * self.speed
                self.twist.angular.z = float(stepBindings[key][3]) * self.turn
                self.timer_active = (
                    False  # Detener el temporizador para un movimiento instantáneo
                )
                self.pub.publish(self.twist)

            # Modificar la velocidad con teclas 'q' y 'z'
            elif key in speedBindings:
                self.speed *= speedBindings[key][0]
                self.turn *= speedBindings[key][1]
                print(vels(self.speed, self.turn))

            else:
                self.x = 0.0
                self.y = 0.0
                self.z = 0.0
                self.th = 0.0
                if key == "\x03":  # CTRL+C para salir
                    self.stop_node()

    def stop_node(self):
        """Método para detener el nodo de forma segura."""
        self.get_logger().info("Stopping the node...")
        self.timer_active = False
        rclpy.shutdown()


def main(args=None):
    global old_settings
    old_settings = termios.tcgetattr(sys.stdin)
    rclpy.init(args=args)
    teleop = TeleopTwistKeyboard()
    try:
        rclpy.spin(teleop)
    except KeyboardInterrupt:
        teleop.get_logger().info("Keyboard interrupt detected. Stopping node.")
    finally:
        # Se asegura de restaurar el terminal al modo normal
        restore_terminal()
        # Detener el nodo de forma segura
        teleop.destroy_node()


if __name__ == "__main__":
    main()
