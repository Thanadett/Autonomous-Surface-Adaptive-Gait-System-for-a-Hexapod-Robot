#!/usr/bin/env python3
"""Gazebo foot contact sensors -> /foot_contacts (hexapod_interfaces/FootContacts).

Simulation stand-in for the limit-switch driver of the real robot (6 switches, not fitted
yet): the six /foot_contacts/<leg> topics (ros_gz_interfaces/Contacts, bridged from the
contact sensors in feet.xacro) are folded into one boolean-per-leg message at a fixed
rate, in the canonical leg order. A leg counts as in contact for hold_s after its last
non-empty contact message - the sensor only publishes while something touches, so an
empty / missing message means "no contact".

force_n stays 0.0 like on the real switches (they are binary), so nothing downstream
learns from a signal the robot will not have.
"""
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from ros_gz_interfaces.msg import Contacts

from hexapod_interfaces.msg import FootContacts

LEGS = ("front_left", "middle_left", "rear_left", "front_right", "middle_right", "rear_right")


class ContactsAggregator(Node):
    def __init__(self) -> None:
        super().__init__("contacts_aggregator")
        self.declare_parameter("rate_hz", 50.0)
        self.declare_parameter("hold_s", 0.025)
        self.hold = float(self.get_parameter("hold_s").value)
        self.last = [None] * 6
        for i, leg in enumerate(LEGS):
            self.create_subscription(Contacts, f"/foot_contacts/{leg}",
                                     lambda msg, i=i: self.on_contact(i, msg), qos_profile_sensor_data)
        self.publisher = self.create_publisher(FootContacts, "/foot_contacts", 10)
        self.create_timer(1.0 / float(self.get_parameter("rate_hz").value), self.publish)

    def on_contact(self, index: int, msg: Contacts) -> None:
        if len(msg.contacts) > 0:
            self.last[index] = self.get_clock().now()

    def publish(self) -> None:
        now = self.get_clock().now()
        out = FootContacts()
        out.header.stamp = now.to_msg()
        out.contact = [t is not None and (now - t).nanoseconds * 1e-9 <= self.hold for t in self.last]
        out.force_n = [0.0] * 6
        self.publisher.publish(out)


def main() -> None:
    rclpy.init()
    node = ContactsAggregator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
