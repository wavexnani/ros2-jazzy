#!/usr/bin/env python3



import pytest
import rclpy
from std_msgs.msg import String
from ros2_fundamentals_examples.py_minimal_publisher import MinimalPublisher


def test_publisher_creation():
    rclpy.init()
    try:
        node = MinimalPublisher()
        assert node.get_name() == "minimal_publisher"

        assert hasattr(node, "publisher_1")
        assert node.publisher_1.topic_name == "/py_example_topic"

    finally:
        rclpy.shutdown()
        
def test_message_counter():
    rclpy.init()
    try:
        node = MinimalPublisher()
        initial_count = node.i
        node.timer_callback()
        assert node.i == initial_count + 1 

    finally:
        rclpy.shutdown()

def test_message_content():
    rclpy.init()
    try:
        node = MinimalPublisher()
        node.i = 5
        msg = String()
        msg.data = 'Hello, world! %d' % node.i
        assert msg.data == 'Hello, world! 5'    

    finally:
        rclpy.shutdown()

if __name__ == "__main__":
    pytest.main(['-v'])