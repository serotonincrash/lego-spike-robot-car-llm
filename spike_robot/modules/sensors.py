"""
Sensors module for car project - essential sensors for vehicle operation.
"""

import distance_sensor
import color_sensor
from hub import port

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
            float: Distance in mm, or None if no sensor
        """
        try:
            return distance_sensor.distance(self.front_distance_port)
        except:
            return None

    def is_obstacle_ahead(self, threshold_mm=250):
        """
        Check if there's an obstacle ahead.

        Args:
            threshold_mm (float): Distance threshold in mm

        Returns:
            bool: True if obstacle detected, False otherwise
        """
        distance = self.get_front_distance()

        return distance is not None and distance < threshold_mm

    def get_line_color(self):
        """
        Get color reading from color sensor (for line following).

        Returns:
            int: Color value, or None if no sensor
        """
        try:
            return color_sensor.color(self.color_sensor_port)
        except:
            return None

    def get_reflected_light(self):
        """
        Get reflected light intensity for line following.

        Returns:
            int: Light intensity (0-100), where black lines give lower values
        """
        try:
            return color_sensor.reflection(self.color_sensor_port)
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