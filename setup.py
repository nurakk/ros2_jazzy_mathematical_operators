from setuptools import find_packages, setup

package_name = 'operators'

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

    maintainer='arun',

    maintainer_email='user@example.com',

    description='ros 2 mathematical operators program',

    license='apache-2.0',

    tests_require=['pytest'],

    entry_points={
        'console_scripts': [
            'mo = operators.mo:main',
        ],
    },
)
