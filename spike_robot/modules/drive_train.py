"""
Drive Train module for controlling robot motors and movement.
"""

from spike import Motor
from spike.control import wait_for_seconds

class DriveTrain:
    def __init__(self, config):
        """
        Initialize the drive train with motors based on configuration.

        Args:
            config: RobotConfig object containing motor ports and settings
        """
        self.left_motor = Motor(config.LEFT_MOTOR_PORT)
        self.right_motor = Motor(config.RIGHT_MOTOR_PORT)

        # Movement settings
        self.default_speed = config.DEFAULT_SPEED
        self.wheel_circumference = config.WHEEL_CIRCUMFERENCE
        self.wheelbase_width = config.WHEELBASE_WIDTH

    def move_forward(self, speed=None, distance=None):
        """
        Move the robot forward.

        Args:
            speed (int): Speed percentage (0-100). Uses default if None.
            distance (float): Distance in cm to move. If None, moves indefinitely.
        """
        if speed is None:
            speed = self.default_speed

        if distance:
            rotations = distance / self.wheel_circumference
            self.left_motor.run_for_rotations(rotations, speed)
            self.right_motor.run_for_rotations(rotations, speed)
        else:
            self.left_motor.start(speed)
            self.right_motor.start(speed)

    def move_backward(self, speed=None, distance=None):
        """
        Move the robot backward.

        Args:
            speed (int): Speed percentage (0-100). Uses default if None.
            distance (float): Distance in cm to move. If None, moves indefinitely.
        """
        if speed is None:
            speed = self.default_speed

        if distance:
            rotations = distance / self.wheel_circumference
            self.left_motor.run_for_rotations(-rotations, speed)
            self.right_motor.run_for_rotations(-rotations, speed)
        else:
            self.left_motor.start(-speed)
            self.right_motor.start(-speed)

    def turn(self, angle, speed=None):
        """
        Turn the robot by a specified angle.

        Args:
            angle (float): Angle in degrees. Positive for right turn, negative for left.
            speed (int): Speed percentage (0-100). Uses default if None.
        """
        if speed is None:
            speed = self.default_speed

        # Calculate wheel rotations needed for the turn
        turn_distance = (abs(angle) / 360) * 3.14159 * self.wheelbase_width
        rotations = turn_distance / self.wheel_circumference

        if angle > 0:  # Right turn
            self.left_motor.run_for_rotations(rotations, speed)
            self.right_motor.run_for_rotations(-rotations, speed)
        else:  # Left turn
            self.left_motor.run_for_rotations(-rotations, speed)
            self.right_motor.run_for_rotations(rotations, speed)

    def pivot_turn(self, angle, speed=None):
        """
        Pivot turn around one wheel.

        Args:
            angle (float): Angle in degrees. Positive for right turn, negative for left.
            speed (int): Speed percentage (0-100). Uses default if None.
        """
        if speed is None:
            speed = self.default_speed

        # Pivot turns use double the distance of regular turns
        turn_distance = (abs(angle) / 360) * 3.14159 * self.wheelbase_width * 2
        rotations = turn_distance / self.wheel_circumference

        if angle > 0:  # Pivot right (left wheel moves)
            self.left_motor.run_for_rotations(rotations, speed)
        else:  # Pivot left (right wheel moves)
            self.right_motor.run_for_rotations(rotations, speed)

    def stop(self):
        """Stop all drive motors."""
        self.left_motor.stop()
        self.right_motor.stop()

    def set_speed(self, speed):
        """
        Set the default speed for movement.

        Args:
            speed (int): Speed percentage (0-100)
        """
        self.default_speed = max(0, min(100, speed))