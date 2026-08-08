# ROS 2 Fundamentals Examples

This package contains simple ROS 2 examples for learning core concepts such as:

- Nodes
- Publishers and subscribers
- Services and clients
- Parameters
- Timers and executors

## Prerequisites

- Ubuntu with ROS 2 installed (for example: Humble)
- `colcon` build tools
- A sourced ROS 2 environment

```bash
source /opt/ros/humble/setup.bash
```

## Build

From your workspace root (`ros2_ws`):

```bash
colcon build --packages-select ros2_fundamentals_examples
```

After building:

```bash
source install/setup.bash
```

## Run Examples

List available executables:

```bash
ros2 pkg executables ros2_fundamentals_examples
```

Run an example node:

```bash
ros2 run ros2_fundamentals_examples <executable_name>
```

## Useful ROS 2 Commands

```bash
ros2 node list
ros2 topic list
ros2 topic echo /topic_name
ros2 service list
ros2 param list
```

## Notes

- Open multiple terminals for publisher/subscriber and service/client demos.
- Source `install/setup.bash` in each terminal before running commands.
