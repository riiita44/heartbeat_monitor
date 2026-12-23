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
grep 'alive' /tmp/heartbeat.log || exit 1

# 通信途絶・復旧のテスト
./install/heartbeat_monitor/lib/heartbeat_monitor/heartbeat &
pub_pid=$!

./install/heartbeat_monitor/lib/heartbeat_monitor/monitor > /tmp/monitor.log 2>&1 &
sub_pid=$!

sleep 5

kill -TERM "$pub_pid"
wait "$pub_pid"

sleep 5

./install/heartbeat_monitor/lib/heartbeat_monitor/heartbeat &
pub_pid=$!

sleep 5

kill -TERM "$pub_pid" "$sub_pid"
wait "$pub_pid"
wait "$sub_pid"

cat /tmp/monitor.log

grep 'alive' /tmp/monitor.log || exit 1
grep 'Communication lost' /tmp/monitor.log || exit 1
grep 'Communication recovered' /tmp/monitor.log || exit 1

echo "All tests passed"
exit 0