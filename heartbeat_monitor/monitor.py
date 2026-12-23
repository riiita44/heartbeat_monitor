# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

import time
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

rclpy.init()
node = Node("monitor")
last_time = time.monotonic()
lost = False

def cb(msg):
    global last_time, lost
    last_time = time.monotonic()

    if lost:
        print("Communication recovered", flush=True)
        lost = False

    print(msg.data, flush=True)

def check():
    global lost

    if time.monotonic() - last_time >= 3.0 and not lost:
        print("Communication lost", flush=True)
        lost = True


def main():
    sub = node.create_subscription(String, "heartbeat", cb, 10)
    node.create_timer(0.5, check)
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass

    node.destroy_node()
    rclpy.try_shutdown()