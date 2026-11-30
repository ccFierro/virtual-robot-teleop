from glob import glob
from setuptools import setup

package_name = 'virtual_robot_teleop'
data_files = [
    ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    ('share/' + package_name + '/config', glob('config/*.yaml')),
    ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
]

setup(name=package_name, version='0.2.0', packages=[package_name],
      data_files=data_files, install_requires=['setuptools'], zip_safe=True,
      maintainer='ROS2 Virtual Lab', maintainer_email='maintainer@example.com',
      description='Teleoperación por teclado', license='MIT',
      entry_points={'console_scripts': ['teleop = virtual_robot_teleop.teleop:main']})
