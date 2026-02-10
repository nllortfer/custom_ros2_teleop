# ROS 2 Teleop Twist Keyboard
This is a custom ROS2 rclpy node to teleop a differential and omnidirecctional robot using the keyboard. This node is a modification of the official ROS2 node. It publishes, as well, a `geometry_msgs/msg/Twist` message to control linear and angular velocity.
This node includes aditional features, as continuous movement, discrete movement, velocity adjustment and exchangable output topic.

## Requirements

*   ROS 2 (Humble)
*   Paquetes de Python: `rclpy`, `geometry_msgs`

## Execution
To run the node, make sure the package is compiled. Then open the terminal and run:
```bash
colcon build
source install/setup.bash
ros2 run garrinator_teleop garrinator_teleop
```
## Instructions
```ASCII⠀
Moving around:

   q    w    e
   a    ·    d
   z    s    x

w: Forward
s: Backward
a/d: Rotate
q/e/z/x: Curve

For Holonomic mode (strafing), hold down the shift key:

   Q    W    E
   A    ·    D
   Z    S    X

W: Forward
S: Backward
A: Left
D: Right
Q/E/Z/X: Diagonal

Moving around only one step:

        i    
   j    ·    l
        k

i: Fordward
k: Backward
j: Left
l: Right

------------------------------
+/- : increase/decrease max speeds by 10%
>/< : increase/decrease only angular speed by 10%
------------------------------
CTRL-C to quit
```
