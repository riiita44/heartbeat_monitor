# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

rclpy.init()
node = Node("monitor")
last_time = time.monotonic()

def cb(msg):
    global last_time
    last_time = time.monotonic()
    print(msg.data)

def check():
    if time.monotonic() - last_time >= 3.0:
        print("Communication lost")


def main():
    sub = node.create_subscription(String, "heartbeat", cb, 10)
    node.create_timer(0.5, check)
    rclpy.spin(node)