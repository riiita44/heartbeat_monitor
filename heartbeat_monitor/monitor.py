# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

rclpy.init()
node = Node("monitor")


def cb(msg):
    print(msg.data)


def main():
    sub = node.create_subscription(String, "heartbeat", cb, 10)
    rclpy.spin(node)