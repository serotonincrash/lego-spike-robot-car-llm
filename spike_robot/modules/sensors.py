"""
Sensors module for car project - essential sensors for vehicle operation.
"""

from spike import ColorSensor, DistanceSensor, UltrasonicSensor
from spike.control import wait_for_seconds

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

        try:
            if config.FRONT_DISTANCE_PORT:
                self.front_distance = DistanceSensor(config.FRONT_DISTANCE_PORT)
        except:
            pass

        try:
            if config.COLOR_SENSOR_PORT:
                self.color_sensor = ColorSensor(config.COLOR_SENSOR_PORT)
        except:
            pass

    def get_front_distance(self):
        """
        Get distance reading from front distance sensor.

        Returns:
            float: Distance in cm, or None if no sensor
        """
        if self.front_distance:
            try:
                return self.front_distance.get_distance_cm()
            except:
                return None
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
        if self.color_sensor:
            try:
                return self.color_sensor.get_color()
            except:
                return None
        return None

    def get_reflected_light(self):
        """
        Get reflected light intensity for line following.

        Returns:
            int: Light intensity (0-100), where black lines give lower values
        """
        if self.color_sensor:
            try:
                return self.color_sensor.get_reflected_light()
            except:
                return None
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