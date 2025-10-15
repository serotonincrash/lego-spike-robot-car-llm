"""
Drive Train module for controlling robot motors and movement.
"""

import motor
from hub import port
import time
import runloop

class DriveTrain:
    def __init__(self, config):
        """
        Initialize the drive train with motors based on configuration.

        Args:
            config: RobotConfig object containing motor ports and settings
        """
        # Use port references based on configuration
        if config.LEFT_MOTOR_PORT == 'E':
            self.left_motor_port = port.E
        elif config.LEFT_MOTOR_PORT == 'F':
            self.left_motor_port = port.F
        else:
            self.left_motor_port = port.E  # default

        if config.RIGHT_MOTOR_PORT == 'F':
            self.right_motor_port = port.F
        elif config.RIGHT_MOTOR_PORT == 'E':
            self.right_motor_port = port.E
        else:
            self.right_motor_port = port.F  # default

        # Movement settings
        self.default_speed = config.DEFAULT_SPEED
        self.wheel_circumference = config.WHEEL_CIRCUMFERENCE
        self.wheelbase_width = config.WHEELBASE_WIDTH
        self.motors_opposed = config.MOTORS_OPPOSED

    async def move_forward(self, speed=None, distance=None):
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
            degree = int(rotations * 360)
            # Run both motors simultaneously with speed in deg/s
            motor_speed = speed * 10  # Convert percentage to reasonable deg/s (0-1000)
            # Determine right motor direction based on motor orientation
            # Since robot moves backward with current logic, reverse it
            right_motor_speed = motor_speed if self.motors_opposed else -motor_speed
            # Start both motors simultaneously (without await to run concurrently)
            motor.run_for_degrees(self.left_motor_port, degree, motor_speed)
            motor.run_for_degrees(self.right_motor_port, degree, right_motor_speed)
            # Wait for motors to complete by calculating expected time
            # Time = degrees / speed * 1000 (to convert seconds to milliseconds)
            expected_time_ms = int((degree / motor_speed) * 1000) if motor_speed != 0 else 1000
            await runloop.sleep_ms(expected_time_ms + 100)  # Add small buffer
        else:
            # Start motors indefinitely with speed in deg/s
            motor_speed = speed * 10
            # Determine right motor direction based on motor orientation
            # Since robot moves backward with current logic, reverse it
            right_motor_speed = motor_speed if self.motors_opposed else -motor_speed
            motor.run(self.left_motor_port, motor_speed)
            motor.run(self.right_motor_port, right_motor_speed)

    async def move_backward(self, speed=None, distance=None):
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
            degrees = int(rotations * 360)
            # Run both motors backward with speed in deg/s
            motor_speed = speed * 10
            # Determine motor directions for backward movement (reverse of forward logic)
            left_motor_speed = -motor_speed
            right_motor_speed = -motor_speed if self.motors_opposed else motor_speed
            # Start both motors simultaneously (without await to run concurrently)
            motor.run_for_degrees(self.left_motor_port, degrees, left_motor_speed)
            motor.run_for_degrees(self.right_motor_port, degrees, right_motor_speed)
            # Wait for motors to complete by calculating expected time
            expected_time_ms = int((degrees / motor_speed) * 1000) if motor_speed != 0 else 1000
            await runloop.sleep_ms(expected_time_ms + 100)  # Add small buffer
        else:
            # Start motors backward indefinitely with speed in deg/s
            motor_speed = speed * 10
            # Determine motor directions for backward movement (reverse of forward logic)
            left_motor_speed = -motor_speed
            right_motor_speed = -motor_speed if self.motors_opposed else motor_speed
            motor.run(self.left_motor_port, left_motor_speed)
            motor.run(self.right_motor_port, right_motor_speed)

    async def turn(self, angle, speed=None):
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
        degrees = int(rotations * 360)

        if angle > 0:  # Right turn
            motor_speed = speed * 10
            await motor.run_for_degrees(self.left_motor_port, degrees, motor_speed)
            await motor.run_for_degrees(self.right_motor_port, degrees, -motor_speed)
        else:  # Left turn
            motor_speed = speed * 10
            await motor.run_for_degrees(self.left_motor_port, degrees, -motor_speed)
            await motor.run_for_degrees(self.right_motor_port, degrees, motor_speed)

    async def pivot_turn(self, angle, speed=None):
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
        degrees = int(rotations * 360)

        if angle > 0:  # Pivot right (left wheel moves)
            motor_speed = speed * 10
            await motor.run_for_degrees(self.left_motor_port, degrees, motor_speed)
        else:  # Pivot left (right wheel moves)
            motor_speed = speed * 10
            await motor.run_for_degrees(self.right_motor_port, degrees, motor_speed)

    def stop(self):
        """Stop all drive motors."""
        motor.stop(self.left_motor_port)
        motor.stop(self.right_motor_port)

    def set_speed(self, speed):
        """
        Set the default speed for movement.

        Args:
            speed (int): Speed percentage (0-100)
        """
        self.default_speed = max(0, min(100, speed))