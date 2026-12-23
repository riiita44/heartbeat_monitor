# heartbeat_monitor

![test](https://github.com/riiita44/heartbeat_monitor/actions/workflows/test.yml/badge.svg)

## 概要 / Overview

ROS 2のノード間の通信途絶および通信復旧を検知するパッケージです。
定期的に送信されるメッセージを監視することで、通信状態を確認できます。

This ROS 2 package detects communication loss and recovery
between nodes by monitoring periodic heartbeat messages.

## 機能 / Features

- 1秒ごとに生存信号を送信する。
- 3秒間メッセージを受信できない場合に警告を表示する。
- 通信が復旧した場合に復旧通知を表示する。

- Sends a heartbeat message every second.
- Displays a warning when no message is received for 3 seconds.
- Displays a notification when communication is restored.

## インストール方法 / Installation

ROS 2 Jazzyがインストールされている環境で、
以下のコマンドを実行してください。

Run the following commands in an environment
with ROS 2 Jazzy installed.

```bash
$ source /opt/ros/jazzy/setup.bash
$ mkdir -p ~/heartbeat_ws/src
$ cd ~/heartbeat_ws/src
$ git clone https://github.com/riiita44/heartbeat_monitor.git
$ cd ~/heartbeat_ws
$ colcon build
$ source install/setup.bash
```

- [ROS 2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)

## 使用方法 / Usage

### ノードの同時起動 / Launch both nodes

以下のコマンドで送信ノードと監視ノードを同時に起動できます。

The following command starts both the publisher and monitor nodes.

```bash
$ ros2 launch heartbeat_monitor heartbeat.launch.py
```

### ノードの個別起動 / Run nodes separately

2つのターミナルを使用してください。
それぞれのターミナルで環境設定を読み込んでください。

Use two terminals and source the workspace in each terminal.

Terminal 1:

```bash
$ source ~/heartbeat_ws/install/setup.bash
$ ros2 run heartbeat_monitor heartbeat
```

Terminal 2:

```bash
$ source ~/heartbeat_ws/install/setup.bash
$ ros2 run heartbeat_monitor monitor
```

送信ノードをCtrl+Cで停止すると、最後の受信から
約3秒後に通信途絶の警告が表示されます。
送信ノードを再起動すると、通信復旧が通知されます。

Stop the publisher using Ctrl+C.
A warning is displayed approximately 3 seconds after
the last received message.
Restart the publisher to confirm communication recovery.

## 実行例 / Example

```
alive
alive
alive
Communication lost
Communication recovered
alive
alive
```

通信途絶および復旧の通知は、状態が変化したときに
一度だけ表示されます。

Loss and recovery notifications are displayed only once
when the communication state changes.

## ノード / Nodes

| ノード / Node | 役割 / Role |
| --- | --- |
| `heartbeat` | 生存信号を送信する（Publisher） / Sends heartbeat messages. |
| `monitor` | 生存信号を受信し、通信状態を監視する（Subscriber） / Receives heartbeat messages and monitors communication. |

## トピック / Topic

| 項目 / Item | 内容 / Details |
| --- | --- |
| Topic name | `/heartbeat` |
| Message type | `std_msgs/msg/String` |
| Message data | `alive` |
| Publish interval | 1 second |
| Timeout | 3 seconds |
| Check interval | 0.5 seconds |

## 注意事項 / Notes

本パッケージはメッセージの受信間隔から通信途絶を
判定するものであり、通信途絶の原因を特定するものではありません。
メッセージの内容にかかわらず、受信間隔によって通信状態を判定します。

This package detects communication loss based on message
reception intervals. It does not identify the cause of the loss.
Communication status is determined by message reception
intervals regardless of the message content.

## 必要なソフトウェア / Requirements

- ROS 2 Jazzy
- Python 3.12
- colcon
- rclpy
- std_msgs
- launch
- launch_ros

## テスト環境 / Test Environment

### ローカル環境 / Local Environment

- Ubuntu 24.04 LTS (WSL2)
- ROS 2 Jazzy
- Python 3.12

### GitHub Actions

- Runner: ubuntu-latest
- Container: ros:jazzy

## テスト方法 / Testing

以下のコマンドで正常通信、通信途絶、通信復旧の
自動テストを実行できます。

The following command runs automated tests for normal
communication, communication loss, and recovery.

```bash
$ cd ~/heartbeat_ws/src/heartbeat_monitor
$ bash test/test.bash
```

すべてのテストが成功すると、以下のメッセージが表示されます。

The following message is displayed when all tests pass.

```
All tests passed
```


## 著作権・ライセンス / Copyright and License

このソフトウェアパッケージは、BSD 3-Clause Licenseの下で
再頒布および使用が許可されます。

This software package is distributed under
the BSD 3-Clause License.

- [LICENSE](./LICENSE)
- Copyright (c) 2026 OKANO RYOTA

本パッケージの制作にあたり、千葉工業大学未来ロボティクス学科の鈴木太郎先生の
ロボットシステム学の講義資料を参考にしました。

This package was developed with reference to the Robot Systems course materials provided by Professor Taro Suzuki of the Department of Advanced Robotics at Chiba Tech.