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
