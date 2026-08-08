#!/bin/bash

cleanup(){
    echo "Restarting ROS 2 demon to cleanup before shutdowning all processes..."
    ros2 daemon stop
    sleep 1
    ros2 daemon start
    echo "Terminating all ROS 2 processes..."
    kill 0
    exit
}

trap 'cleanup' SIGINT 

ros2 run ros2_fundamentals_examples py_minimal_publisher.py &
sleep 2
ros2 run ros2_fundamentals_examples py_minimal_subscriber.py 