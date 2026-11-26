"""Plan + execute one goal for the Panda arm. Needs demo.launch.py running."""
import os
import time

import rclpy
from geometry_msgs.msg import PoseStamped
from moveit.planning import MoveItPy


def main():
    rclpy.init()
    panda = MoveItPy(node_name="moveit_py")
    arm = panda.get_planning_component("panda_arm")

    time.sleep(3)  # wait for the first /joint_states, else the start state is empty

    goal = PoseStamped()
    goal.header.frame_id = "panda_link0"  # robot base
    goal.pose.position.x = 0.3
    goal.pose.position.y = 0.2
    goal.pose.position.z = 0.5
    goal.pose.orientation.x = 1.0  # 180 deg around x = gripper pointing down
    goal.pose.orientation.w = 0.0  # (the default w is 1, so it must be set)

    arm.set_start_state_to_current_state()
    arm.set_goal_state(pose_stamped_msg=goal, pose_link="panda_link8")
    result = arm.plan()
    if result:
        panda.execute(result.trajectory, controllers=[])
        print("Goal executed", flush=True)
    else:
        print("Planning failed", flush=True)
    # ponytail: moveit_py segfaults during its own cleanup on exit (Jazzy); the goal is done, so skip cleanup
    os._exit(0)
