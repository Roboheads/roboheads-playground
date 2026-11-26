# RoboHeads Playground

Practice repo for the first RoboHeads training (Git + GitHub). Nothing here matters, break things freely.

## Exercise

1. **Fork** this repo (button top right).
2. Clone **your fork**: `git clone https://github.com/<your-username>/roboheads-playground.git`
3. `cd roboheads-playground`
4. `git switch -c <your-name>`
5. Create `people/<your-name>.md` with one sentence about yourself.
6. `git add people/<your-name>.md`
7. `git commit -m "Add <your-name>"`
8. `git push -u origin <your-name>`
9. On GitHub, open a **Pull Request** from your branch to `Roboheads/roboheads-playground` `main`.

Use `git status` after every step.

## ROS 2 + Gazebo + RViz (dev container)

You only need Docker Desktop and VS Code with the Dev Containers extension. Same steps on Windows, Mac and Linux.

1. Open the repo in VS Code and choose **Reopen in Container** (first build takes a few minutes).
2. Open <http://localhost:6080> in your browser and click **Connect**. Password: `vscode`. This is the container's desktop.
3. In the VS Code terminal (inside the container) run `rviz2`, or the TurtleBot3 launch. The windows appear in the browser desktop.

Rendering is on the CPU, so Gazebo can be slow. That is expected.

## MoveIt 2 (Panda arm, simulated)

MoveIt 2 and a ready Panda config are in the container. The arm is fake (ros2_control `mock_components`), so no robot is needed.

1. In the container terminal, build our package once:
   ```
   cd ~/ros2_ws && colcon build --packages-select panda_goal && source install/setup.bash
   ```
2. Start the demo (RViz opens in the browser desktop, wait ~20 s):
   ```
   ros2 launch moveit_resources_panda_moveit_config demo.launch.py
   ```
3. **Goal from RViz:** in the *MotionPlanning* panel, drag the orange arm with the interactive marker (or pick **Goal State → `<random valid>`**), then press **Plan & Execute**. The arm moves slowly (velocity scaling 0.10).
4. **Goal from code:** open a second terminal (`source ~/ros2_ws/install/setup.bash`) and run
   ```
   ros2 launch panda_goal goal.launch.py
   ```
   It plans and executes one pose goal. The code is `ros2_ws/src/panda_goal/panda_goal/move_to_pose.py` (Python, `moveit_py`); change the numbers and re-run.

Ignore the red `No 3D sensor plugin(s)` and `/recognize_objects not available` messages, they are harmless.
