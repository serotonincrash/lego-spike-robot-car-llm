"""
Robot configuration settings for the LEGO SPIKE car project.
"""

class RobotConfig:
    """Configuration class for robot hardware and behavior settings."""

    # Motor ports
    LEFT_MOTOR_PORT = 'E'# Left wheel motor
    RIGHT_MOTOR_PORT = 'F'# Right wheel motor

    # Motor orientation settings
    # Set to True if motors are mounted facing opposite directions (common in differential drive)
    # Set to False if motors are mounted facing the same direction
    MOTORS_OPPOSED = False

    # Sensor ports
    FRONT_DISTANCE_PORT = 'A'# Front-facing distance sensor
    COLOR_SENSOR_PORT = 'B'    # Color sensor for line following

    # Movement settings
    DEFAULT_SPEED = 50        # Default speed percentage (0-100)
    TURN_SPEED = 30        # Speed for turning maneuvers

    # Physical dimensions (adjust based on your car)
    WHEEL_CIRCUMFERENCE = 17.6# Circumference of wheels in cm
    WHEELBASE_WIDTH = 12.0    # Distance between wheels in cm

    # Sensor thresholds
    OBSTACLE_THRESHOLD = 250# Distance in mm to consider obstacle (25cm)
    LINE_THRESHOLD = 40        # Light threshold for line detection
    OFF_TRACK_THRESHOLD = 85# Light threshold to detect off-track

    # Program settings
    MAIN_LOOP_DELAY = 0.1      # Delay between main loop iterations (seconds)
    MAX_RUN_TIME = 60          # Maximum run time in seconds

    # Debug settings
    DEBUG_MODE = True          # Enable debug output
    SHOW_BATTERY_STARTUP = True