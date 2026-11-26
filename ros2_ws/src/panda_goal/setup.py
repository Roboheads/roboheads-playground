from setuptools import find_packages, setup

package_name = 'panda_goal'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/goal.launch.py']),
        ('share/' + package_name + '/config', ['config/moveit_py.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ubuntu',
    maintainer_email='dim.dimitriadis03@gmail.com',
    description='Send a MoveIt goal to the mock Panda from Python (moveit_py)',
    license='Apache-2.0',
    entry_points={'console_scripts': ['move_to_pose = panda_goal.move_to_pose:main']},
)
