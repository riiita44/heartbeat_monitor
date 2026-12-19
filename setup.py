from setuptools import find_packages, setup

package_name = 'heartbeat_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='OKANO RYOTA',
    maintainer_email='manmanmanbou04@icloud.com',
    description='Detects communication loss between ROS 2 nodes.',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
          'heartbeat = heartbeat_monitor.heartbeat:main',
           'monitor = heartbeat_monitor.monitor:main',
        ],
    },
)
