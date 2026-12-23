# SPDX-FileCopyrightText: 2026 OKANO RYOTA
# SPDX-License-Identifier: BSD-3-Clause

import launch
import launch_ros.actions


def generate_launch_description():
    heartbeat = launch_ros.actions.Node(
        package='heartbeat_monitor',
        executable='heartbeat',
    )

    monitor = launch_ros.actions.Node(
        package='heartbeat_monitor',
        executable='monitor',
        output='screen'
    )

    return launch.LaunchDescription([heartbeat, monitor])