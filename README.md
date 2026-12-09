# ROS 2 Jazzy – Mathematical Operators

## 1. Introduction

This experiment demonstrates the implementation of basic mathematical operations using ROS 2 Jazzy and Python.

The program collects two integer inputs from the user and performs four mathematical operations: addition, subtraction, multiplication, and division. Zero is not accepted as an input value.

## 2. Objectives

- To create a Python-based ROS 2 package using `ament_python`.
- To collect two user inputs through a ROS 2 node.
- To implement addition, subtraction, multiplication, and division.
- To validate user inputs and prevent zero-value inputs.
- To execute a Python program using the ROS 2 command-line interface.

## 3. Software Requirements

| Component | Specification |
|---|---|
| Operating System | Ubuntu 24.04 LTS |
| ROS Distribution | ROS 2 Jazzy |
| Programming Language | Python 3 |
| Build System | ament_python |
| Build Tool | colcon |

## 4. Project Specifications

| Component | Name |
|---|---|
| Workspace | `mathop` |
| Package | `operators` |
| Python File | `mo.py` |
| Executable | `mo` |
| Node Name | `mathematical_operators` |

## 5. Mathematical Operations

The program performs the following operations:

1. Addition: A + B
2. Subtraction: A - B
3. Multiplication: A × B
4. Division: A / B

### Input Validation

- Two integer inputs, A and B, are collected from the user.
- A must not be zero.
- B must not be zero.
- If the user enters zero, the program requests the input again.
- Positive and negative integers are accepted.

## 6. Procedure

### Step 1: Source ROS 2 Jazzy

Open a terminal and execute:

```bash
source /opt/ros/jazzy/setup.bash
```

This command loads the ROS 2 Jazzy environment.

### Step 2: Create the workspace

```bash
mkdir -p ~/mathop/src
```

This command creates the ROS 2 workspace named `mathop` and its source directory.

### Step 3: Navigate to the workspace

```bash
cd ~/mathop/src
```

This command moves into the source directory.

### Step 4: Create the ROS 2 package

```bash
ros2 pkg create --build-type ament_python operators --dependencies rclpy
```

This command creates a Python-based ROS 2 package named `operators` with the `rclpy` dependency.

### Step 5: Navigate to the Python package directory

```bash
cd ~/mathop/src/operators/operators
```

### Step 6: Create the Python file

```bash
touch mo.py
```

This command creates the Python file named `mo.py`.

### Step 7: Open the Python file

```bash
gedit mo.py
```

Enter the following Python program.

## 7. Python Program

### File: mo.py

```python
import rclpy
from rclpy.node import Node


class mathematicaloperators(Node):

    def __init__(self):
        super().__init__('mathematical_operators')

        self.get_logger().info(
            'mathematical operators program started'
        )

        # collect first input

        while True:
            try:
                a = int(input('enter the first number (a): '))

                if a != 0:
                    break
                else:
                    print('zero is not allowed. enter again.')

            except ValueError:
                print('invalid input. enter an integer.')

        # collect second input

        while True:
            try:
                b = int(input('enter the second number (b): '))

                if b != 0:
                    break
                else:
                    print('zero is not allowed. enter again.')

            except ValueError:
                print('invalid input. enter an integer.')

        # mathematical operations

        addition = a + b
        subtraction = a - b
        multiplication = a * b
        division = a / b

        # display results

        print('\n----- mathematical operators -----')

        print('a =', a)
        print('b =', b)

        print('\naddition       :', addition)
        print('subtraction    :', subtraction)
        print('multiplication :', multiplication)
        print('division       :', division)

        print('----------------------------------')

        self.get_logger().info(
            'all mathematical operations completed'
        )


def main(args=None):

    rclpy.init(args=args)

    node = mathematicaloperators()

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## 8. Configure setup.py

Navigate to the package directory:

```bash
cd ~/mathop/src/operators
```

Open the setup.py file:

```bash
gedit setup.py
```

Replace the complete contents with the following:

### File: setup.py

```python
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

    maintainer_email='your_email@example.com',

    description='ros 2 mathematical operators program',

    license='apache-2.0',

    tests_require=['pytest'],

    entry_points={
        'console_scripts': [
            'mo = operators.mo:main',
        ],
    },
)
```

**Important:** The executable name `mo` is the same as the Python filename `mo.py`.

## 9. Verify package.xml

Open the package.xml file:

```bash
gedit package.xml
```

Ensure that the following entries are present:

```xml
<name>operators</name>

<exec_depend>rclpy</exec_depend>
```

Save the file.

## 10. Build the ROS 2 Workspace

### Step 1: Navigate to the workspace

```bash
cd ~/mathop
```

### Step 2: Source ROS 2 Jazzy

```bash
source /opt/ros/jazzy/setup.bash
```

### Step 3: Build the package

```bash
colcon build
```

This command builds the ROS 2 package.

### Step 4: Source the workspace

```bash
source install/setup.bash
```

This command makes the newly built package available in the current terminal.

### Step 5: Verify package installation

```bash
ros2 pkg list | grep operators
```

Expected output:

```text
operators
```

## 11. Execute the ROS 2 Program

Run the following command:

```bash
ros2 run operators mo
```

This command executes the `mo` Python program through the ROS 2 command-line interface.

## 12. Expected Output

For example, consider:

A = 20

B = 4

```text
[INFO] mathematical operators program started

enter the first number (a): 20
enter the second number (b): 4

----- mathematical operators -----

a = 20
b = 4

addition       : 24
subtraction    : 16
multiplication : 80
division       : 5.0

----------------------------------

[INFO] all mathematical operations completed
```

## 13. Input Validation

The program does not accept zero as an input.

Example:

```text
enter the first number (a): 0

zero is not allowed. enter again.

enter the first number (a): 10

enter the second number (b): 0

zero is not allowed. enter again.

enter the second number (b): 5
```

The program accepts negative integers and positive integers.

## 14. Experimental Test Cases

| Sl. No. | Input A | Input B | Expected Behaviour |
|---|---:|---:|---|
| 1 | 10 | 5 | Perform all four operations |
| 2 | 0 | 5 | Reject A and request again |
| 3 | 10 | 0 | Reject B and request again |
| 4 | -10 | 5 | Accept negative input |
| 5 | 10 | -5 | Accept negative input |
| 6 | -10 | -5 | Accept both negative inputs |
| 7 | 100 | 20 | Perform all four operations |

## 15. Project Directory Structure

```text
mathop/
│
├── src/
│   └── operators/
│       │
│       ├── operators/
│       │   ├── __init__.py
│       │   └── mo.py
│       │
│       ├── resource/
│       │   └── operators
│       │
│       ├── test/
│       │
│       ├── package.xml
│       ├── setup.py
│       └── setup.cfg
│
├── build/
├── install/
└── log/
```

## 16. Important ROS 2 Commands – Quick Reference

| Command | Purpose |
|---|---|
| `mkdir -p ~/mathop/src` | Create workspace |
| `cd ~/mathop/src` | Navigate to source directory |
| `ros2 pkg create --build-type ament_python operators --dependencies rclpy` | Create ROS 2 package |
| `touch mo.py` | Create Python file |
| `colcon build` | Build workspace |
| `source install/setup.bash` | Source workspace |
| `ros2 pkg list` | List available ROS 2 packages |
| `ros2 run operators mo` | Execute mathematical operators |

## 17. Conclusion

The experiment successfully demonstrates the implementation of four basic mathematical operations using ROS 2 Jazzy and Python. A ROS 2 Python package is created, and two non-zero integer inputs are collected from the user. The program performs addition, subtraction, multiplication, and division and displays the corresponding results.

---

**Repository:** ros2_jazzy_mathematical_operators

**Author:** Arun Kumar K

**Platform:** ROS 2 Jazzy | Ubuntu 24.04 | Python 3
