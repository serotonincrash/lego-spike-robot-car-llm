#!/usr/bin/env python3
"""
LEGO SPIKE Car Project - Complete Single File
All code combined into one file for easy upload to SPIKE app.
Copy and paste this entire file into a single Python project in the SPIKE app.
"""

# LEGO SPIKE imports - correct component names for 2025
import motor
from hub import port
import color_sensor
import distance_sensor
import light_matrix
import speaker
import runloop
import time

# Configuration Settings
class RobotConfig:
    """Configuration class for robot hardware and behavior settings."""

    # Motor ports
    LEFT_MOTOR_PORT = 'E'   # Left wheel motor
    RIGHT_MOTOR_PORT = 'F'  # Right wheel motor

    # Sensor ports
    FRONT_DISTANCE_PORT = 'A'  # Front-facing distance sensor
    COLOR_SENSOR_PORT = 'B'    # Color sensor for line following

    # Movement settings
    DEFAULT_SPEED = 50         # Default speed percentage (0-100)
    TURN_SPEED = 30           # Speed for turning maneuvers

    # Physical dimensions (adjust based on your car)
    WHEEL_CIRCUMFERENCE = 17.6  # Circumference of wheels in cm
    WHEELBASE_WIDTH = 12.0     # Distance between wheels in cm

    # Sensor thresholds
    OBSTACLE_THRESHOLD = 25     # Distance in cm to consider obstacle
    LINE_THRESHOLD = 40        # Light threshold for line detection
    OFF_TRACK_THRESHOLD = 85   # Light threshold to detect off-track

    # Program settings
    MAIN_LOOP_DELAY = 0.1      # Delay between main loop iterations (seconds)
    MAX_RUN_TIME = 60          # Maximum run time in seconds

    # Debug settings
    DEBUG_MODE = True          # Enable debug output
    SHOW_BATTERY_STARTUP = True

# Drive Train Module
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
            degrees = rotations * 360
            # Run both motors simultaneously
            await motor.run_for_degrees(self.left_motor_port, degrees, speed * 7.2)  # Convert percentage to deg/s
            await motor.run_for_degrees(self.right_motor_port, degrees, speed * 7.2)
        else:
            # Start motors indefinitely
            motor.run(self.left_motor_port, speed * 7.2)
            motor.run(self.right_motor_port, speed * 7.2)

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
            degrees = rotations * 360
            # Run both motors backward
            await motor.run_for_degrees(self.left_motor_port, degrees, -speed * 7.2)
            await motor.run_for_degrees(self.right_motor_port, degrees, -speed * 7.2)
        else:
            # Start motors backward indefinitely
            motor.run(self.left_motor_port, -speed * 7.2)
            motor.run(self.right_motor_port, -speed * 7.2)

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
        degrees = rotations * 360

        if angle > 0:  # Right turn
            await motor.run_for_degrees(self.left_motor_port, degrees, speed * 7.2)
            await motor.run_for_degrees(self.right_motor_port, degrees, -speed * 7.2)
        else:  # Left turn
            await motor.run_for_degrees(self.left_motor_port, degrees, -speed * 7.2)
            await motor.run_for_degrees(self.right_motor_port, degrees, speed * 7.2)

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
        degrees = rotations * 360

        if angle > 0:  # Pivot right (left wheel moves)
            await motor.run_for_degrees(self.left_motor_port, degrees, speed * 7.2)
        else:  # Pivot left (right wheel moves)
            await motor.run_for_degrees(self.right_motor_port, degrees, speed * 7.2)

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

# Car Sensors Module
class CarSensors:
    def __init__(self, config):
        """
        Initialize car sensors based on configuration.

        Args:
            config: RobotConfig object containing sensor ports and settings
        """
        # Front distance sensor for obstacle detection
        self.front_distance = None
        # Color sensor for line following or surface detection
        self.color_sensor = None

        # Use port references based on configuration
        if config.FRONT_DISTANCE_PORT == 'A':
            self.front_distance_port = port.A
        elif config.FRONT_DISTANCE_PORT == 'B':
            self.front_distance_port = port.B
        else:
            self.front_distance_port = port.A  # default

        if config.COLOR_SENSOR_PORT == 'B':
            self.color_sensor_port = port.B
        elif config.COLOR_SENSOR_PORT == 'A':
            self.color_sensor_port = port.A
        else:
            self.color_sensor_port = port.B  # default

    def get_front_distance(self):
        """
        Get distance reading from front distance sensor.

        Returns:
            float: Distance in cm, or None if no sensor
        """
        try:
            return distance_sensor.get(self.front_distance_port)
        except:
            return None

    def is_obstacle_ahead(self, threshold_cm=30):
        """
        Check if there's an obstacle ahead.

        Args:
            threshold_cm (float): Distance threshold in cm

        Returns:
            bool: True if obstacle detected, False otherwise
        """
        distance = self.get_front_distance()
        return distance is not None and distance < threshold_cm

    def get_line_color(self):
        """
        Get color reading from color sensor (for line following).

        Returns:
            str: Color name ('black', 'white', etc.), or None if no sensor
        """
        try:
            return color_sensor.get_color(self.color_sensor_port)
        except:
            return None

    def get_reflected_light(self):
        """
        Get reflected light intensity for line following.

        Returns:
            int: Light intensity (0-100), where black lines give lower values
        """
        try:
            return color_sensor.get_reflected_light(self.color_sensor_port)
        except:
            return None

    def is_on_line(self, threshold=50):
        """
        Check if car is on a line (assuming dark line on light surface).

        Args:
            threshold (int): Light threshold below which we consider it a line

        Returns:
            bool: True if on line, False otherwise
        """
        light_value = self.get_reflected_light()
        return light_value is not None and light_value < threshold

    def is_off_track(self, high_threshold=80):
        """
        Check if car is off track (too much light - probably off the line).

        Args:
            high_threshold (int): Light threshold above which we consider off track

        Returns:
            bool: True if off track, False otherwise
        """
        light_value = self.get_reflected_light()
        return light_value is not None and light_value > high_threshold

# Display Module
class DisplayManager:
    def __init__(self, hub):
        """
        Initialize display manager.

        Args:
            hub: PrimeHub object
        """
        self.hub = hub
        self.light_matrix = light_matrix
        self.speaker = speaker

    def show_message(self, message, duration=2):
        """
        Show a message on the hub display.

        Args:
            message (str): Message to display
            duration (int): Duration in seconds to show message
        """
        light_matrix.show_message(message)
        if duration > 0:
            time.sleep(duration)

    def show_image(self, image_name):
        """
        Show a pre-defined image on the display.

        Args:
            image_name (str): Name of the image to show
        """
        self.light_matrix.show_image(image_name)

    def set_pixel(self, x, y, brightness=100):
        """
        Set a specific pixel on the display.

        Args:
            x (int): X coordinate (0-4)
            y (int): Y coordinate (0-4)
            brightness (int): Brightness (0-100)
        """
        self.light_matrix.set_pixel(x, y, brightness)

    def clear_display(self):
        """Clear the display."""
        self.light_matrix.off()

    def play_sound(self, sound_name):
        """
        Play a sound effect.

        Args:
            sound_name (str): Name of the sound to play
        """
        speaker.play_sound(sound_name)

    def beep(self, frequency=440, duration=0.1):
        """
        Play a beep sound.

        Args:
            frequency (int): Frequency in Hz
            duration (float): Duration in seconds
        """
        speaker.beep(frequency, duration)

    def show_battery_level(self):
        """Display current battery level."""
        battery_level = self.hub.battery.capacity_left()
        self.show_message("Battery: " + str(battery_level) + "%")

    def show_arrow(self, direction):
        """
        Show an arrow pointing in the specified direction.

        Args:
            direction (str): 'up', 'down', 'left', 'right'
        """
        arrow_patterns = {
            'up': [
                [0, 0, 100, 0, 0],
                [0, 100, 100, 100, 0],
                [100, 100, 100, 100, 100],
                [0, 100, 100, 100, 0],
                [0, 100, 100, 100, 0]
            ],
            'down': [
                [0, 100, 100, 100, 0],
                [0, 100, 100, 100, 0],
                [100, 100, 100, 100, 100],
                [0, 100, 100, 100, 0],
                [0, 0, 100, 0, 0]
            ],
            'left': [
                [0, 0, 100, 100, 100],
                [0, 100, 100, 100, 0],
                [100, 100, 100, 0, 0],
                [0, 100, 100, 100, 0],
                [0, 0, 100, 100, 100]
            ],
            'right': [
                [100, 100, 100, 0, 0],
                [0, 100, 100, 100, 0],
                [0, 0, 100, 100, 100],
                [0, 100, 100, 100, 0],
                [100, 100, 100, 0, 0]
            ]
        }

        if direction in arrow_patterns:
            for y, row in enumerate(arrow_patterns[direction]):
                for x, brightness in enumerate(row):
                    self.light_matrix.set_pixel(x, y, brightness)

# Main Robot Class
class Robot:
    def __init__(self):
        """Initialize the robot with all components."""
        self.hub = hub
        self.config = RobotConfig()

        # Initialize robot components
        self.drive = DriveTrain(self.config)
        self.sensors = CarSensors(self.config)
        self.display = DisplayManager(self.hub)

        # Display startup message
        self.display.show_message("Robot Ready!", 2)

        # Show battery level if enabled
        if self.config.SHOW_BATTERY_STARTUP:
            self.display.show_battery_level()

    async def run_main_program(self):
        """Main robot program logic with obstacle avoidance."""
        try:
            self.display.show_message("Starting...", 1)
            self.display.play_sound('Start')

            # Example main loop with obstacle avoidance
            start_time = time.ticks_ms()
            max_time_ms = self.config.MAX_RUN_TIME * 1000

            while time.ticks_diff(time.ticks_ms(), start_time) < max_time_ms:
                # Read sensors
                distance = self.sensors.get_front_distance()

                if self.config.DEBUG_MODE:
                    dist_value = int(distance) if distance else 0
                    self.display.show_message("Dist: " + str(dist_value), 0.5)

                # Obstacle avoidance logic
                if self.sensors.is_obstacle_ahead(self.config.OBSTACLE_THRESHOLD):
                    self.display.show_arrow('left')
                    self.display.play_sound('Collision')

                    # Stop and turn to avoid obstacle
                    self.drive.stop()
                    time.sleep(0.2)

                    # Turn right 90 degrees
                    await self.drive.turn(90, self.config.TURN_SPEED)
                    time.sleep(0.5)

                    # Move forward a bit
                    await self.drive.move_forward(40, distance=15)
                    time.sleep(0.5)

                    # Turn left 90 degrees to get back on track
                    await self.drive.turn(-90, self.config.TURN_SPEED)
                    time.sleep(0.5)
                else:
                    # No obstacle, move forward straight
                    self.display.show_arrow('up')
                    # Move forward for a short distance, then continue checking
                    await self.drive.move_forward(self.config.DEFAULT_SPEED, distance=5)

                time.sleep(self.config.MAIN_LOOP_DELAY)

            # Stop all motors
            self.drive.stop()
            self.display.show_message("Done!", 2)
            self.display.play_sound('Tada')

        except Exception as e:
            self.display.show_message("Error!", 2)
            self.display.play_sound('Error')
            self.drive.stop()
            raise e

    def run_line_following_demo(self):
        """Demo program for line following (if you have a line track)."""
        try:
            self.display.show_message("Line Follow", 2)
            self.display.play_sound('Start')

            program_timer = timer()
            while program_timer.now() < self.config.MAX_RUN_TIME:
                light_value = self.sensors.get_reflected_light()

                if light_value is None:
                    self.display.show_message("No Color!", 1)
                    break

                # Simple line following logic
                if self.sensors.is_on_line(self.config.LINE_THRESHOLD):
                    # On the line, go straight
                    self.drive.move_forward(30)
                    self.display.set_pixel(2, 2, 100)  # Center pixel
                elif self.sensors.is_off_track(self.config.OFF_TRACK_THRESHOLD):
                    # Way off track, stop and turn
                    self.drive.stop()
                    self.display.set_pixel(2, 2, 0)
                    self.drive.turn(45, 20)
                else:
                    # Slightly off line, correct course
                    self.drive.pivot_turn(15, 25)

                wait_for_seconds(0.1)

            self.drive.stop()
            self.display.show_message("Done!", 2)

        except Exception as e:
            self.display.show_message("Error!", 2)
            self.display.play_sound('Error')
            self.drive.stop()
            raise e

# Main function to run the robot
async def main():
    """Main function to run the robot."""
    robot = Robot()

    # Choose which program to run:
    await robot.run_main_program()        # Obstacle avoidance
    # await robot.run_line_following_demo()   # Line following (uncomment to use)

    # For testing individual components:
    # await robot.drive.move_forward(50, distance=20)
    # await robot.drive.turn(90)
    # robot.drive.stop()

# Run the main program using runloop
runloop.run(main())