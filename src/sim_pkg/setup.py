import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'sim_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.py')),

        (os.path.join('share', package_name, 'urdf'),
            glob('urdf/*')),

        (os.path.join('share', package_name, 'worlds'),
            glob('worlds/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sabale',
    maintainer_email='dksabale05@gmail.com',
    description='ROS 2 Gazebo robot simulation package',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'obstacle_stop = sim_pkg.obstacle_stop_node:main',
    ],
},
)
