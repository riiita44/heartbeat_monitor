#!/bin/bash
# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/heartbeat_ws" || exit 1
source /opt/ros/jazzy/setup.bash
colcon build || exit 1
source install/setup.bash

timeout -s INT 10 ros2 launch heartbeat_monitor heartbeat.launch.py > /tmp/heartbeat.log 2>&1

cat /tmp/heartbeat.log
grep 'alive' /tmp/heartbeat.log