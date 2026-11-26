# ROS 2 Jazzy for the RoboHeads trainings: desktop (rqt, RViz, demo nodes) + colcon
FROM osrf/ros:jazzy-desktop

RUN apt-get update \
    && apt-get install -y --no-install-recommends ros-dev-tools python3-pip git nano \
    && rm -rf /var/lib/apt/lists/*

# Week 3: Gazebo (via ros_gz) + TurtleBot3 sim and teleop
RUN apt-get update \
    && apt-get install -y --no-install-recommends ros-jazzy-turtlebot3-gazebo ros-jazzy-turtlebot3-teleop \
    && rm -rf /var/lib/apt/lists/*
# Week 4: SLAM + Nav2 in the TurtleBot3 sim
RUN apt-get update \
    && apt-get install -y --no-install-recommends ros-jazzy-navigation2 ros-jazzy-nav2-bringup ros-jazzy-slam-toolbox \
    && rm -rf /var/lib/apt/lists/*

# MoveIt 2 + Panda config (moveit_resources_panda_moveit_config; ros2_control with mock hardware) + moveit_py
RUN apt-get update \
    && apt-get install -y --no-install-recommends ros-jazzy-moveit ros-jazzy-moveit-py ros-jazzy-moveit-resources-panda-moveit-config \
       ros-jazzy-joint-trajectory-controller ros-jazzy-rviz-visual-tools ros-jazzy-ros2controlcli \
    && rm -rf /var/lib/apt/lists/*

# Xpra from the official repo (Ubuntu's 3.1.5 is too old for current 6.x native clients); xvfb is its virtual X server
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates wget lsb-release \
    && wget -O /usr/share/keyrings/xpra.asc https://xpra.org/xpra.asc \
    && wget -O /etc/apt/sources.list.d/xpra.sources https://raw.githubusercontent.com/Xpra-org/xpra/master/packaging/repos/$(lsb_release -cs)/xpra.sources \
    && apt-get update \
    && apt-get install -y xpra xvfb \
    && rm -rf /var/lib/apt/lists/*

# Gazebo's default ogre2 renderer segfaults on software GL (no GPU) in the virtual desktop; ogre1 works
RUN sed -i 's#<render_engine>ogre2</render_engine>#<render_engine>ogre</render_engine>#' /opt/ros/jazzy/share/turtlebot3_gazebo/worlds/*.world
