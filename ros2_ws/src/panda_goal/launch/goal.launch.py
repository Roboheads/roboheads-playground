from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    # same Panda config that demo.launch.py uses, plus our moveit_py settings
    config = (
        MoveItConfigsBuilder("moveit_resources_panda")
        .robot_description(file_path="config/panda.urdf.xacro")
        .robot_description_semantic(file_path="config/panda.srdf")
        .trajectory_execution(file_path="config/gripper_moveit_controllers.yaml")
        .planning_pipelines(pipelines=["ompl"])
        .moveit_cpp(file_path=os.path.join(get_package_share_directory("panda_goal"), "config", "moveit_py.yaml"))
        .to_moveit_configs()
    )
    return LaunchDescription([
        Node(package="panda_goal", executable="move_to_pose", name="moveit_py",
             output="screen", parameters=[config.to_dict()]),
    ])
