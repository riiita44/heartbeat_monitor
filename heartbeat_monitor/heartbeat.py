# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

rclpy.init()
node = Node("heartbeat")
pub = node.create_publisher(String, "heartbeat", 10)


def cb():
  msg = String()
  msg.data = "alive"
  pub.publish(msg)

def main():
  node.create_timer(1.0, cb)
  try:
      rclpy.spin(node)
  except (KeyboardInterrupt, ExternalShutdownException):
      pass

  node.destroy_node()
  rclpy.try_shutdown()