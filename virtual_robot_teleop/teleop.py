"""Teleoperación de terminal; publica /cmd_vel sin conocer el servidor."""
from __future__ import annotations

import os
import select
import sys
import termios
import time
import tty

from geometry_msgs.msg import Twist
from rclpy.node import Node
import rclpy


class Teleop(Node):
    def __init__(self):
        super().__init__("virtual_robot_teleop")
        for name, value in (("linear_speed_m_s", 0.12), ("angular_speed_rad_s", 0.8),
                            ("publish_hz", 20.0), ("key_timeout_s", 0.3)):
            self.declare_parameter(name, value)
        if not 1 <= self.param("publish_hz") <= 50 or not 0 < self.param("key_timeout_s") <= 10:
            raise ValueError("publish_hz o key_timeout_s fuera de límites")
        self.publisher = self.create_publisher(Twist, "/cmd_vel", 10)
        self.command = (0.0, 0.0)
        self.last_key = 0.0

    def param(self, name):
        return float(self.get_parameter(name).value)

    def key(self, value: str):
        linear, angular = self.param("linear_speed_m_s"), self.param("angular_speed_rad_s")
        commands = {"w": (linear, 0.0), "s": (-linear, 0.0),
                    "a": (0.0, angular), "d": (0.0, -angular),
                    "x": (0.0, 0.0), " ": (0.0, 0.0)}
        if value in commands:
            self.command = commands[value]
            self.last_key = time.monotonic()

    def publish(self):
        if time.monotonic() - self.last_key > self.param("key_timeout_s"):
            self.command = (0.0, 0.0)
        message = Twist()
        message.linear.x, message.angular.z = self.command
        self.publisher.publish(message)

    def stop(self):
        self.command = (0.0, 0.0)
        self.last_key = time.monotonic()
        self.publish()


def main():
    if not sys.stdin.isatty():
        raise RuntimeError("Ejecute teleop en una terminal interactiva")
    rclpy.init()
    node = Teleop()
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        print("w/s: avance/retroceso; a/d: giro; espacio o x: detener; q: salir", flush=True)
        period = 1 / node.param("publish_hz")
        while rclpy.ok():
            ready, _, _ = select.select([sys.stdin], [], [], period)
            if ready:
                key = os.read(fd, 1).decode("utf-8", errors="ignore").lower()
                if key == "q":
                    break
                node.key(key)
            node.publish()
            rclpy.spin_once(node, timeout_sec=0)
    except KeyboardInterrupt:
        pass
    finally:
        node.stop()
        time.sleep(0.05)
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
