#!/usr/bin/env python3
"""
LEGO SPIKE Robot Main Program
This is the entry point for the SPIKE robot project.
"""

from spike import PrimeHub, LightMatrix, Button, Speaker
from spike.control import wait_for_seconds, Timer

# Import custom modules
from modules.drive_train import DriveTrain
from modules.sensors import Sensors
from modules.display import DisplayManager
from config.settings import RobotConfig

class Robot:
    def __init__(self):
        """Initialize the robot with all components."""
        self.hub = PrimeHub()
        self.config = RobotConfig()

        # Initialize robot components
        self.drive = DriveTrain(self.config)
        self.sensors = Sensors(self.config)
        self.display = DisplayManager(self.hub)

        # Display startup message
        self.display.show_message("Robot Ready!", 2)

    def run_main_program(self):
        """Main robot program logic."""
        try:
            self.display.show_message("Starting...", 1)

            # Example main loop
            timer = Timer()
            while timer.now() < 30:  # Run for 30 seconds
                # Read sensors
                distance = self.sensors.get_distance()
                color = self.sensors.get_color()

                # Simple obstacle avoidance
                if distance < 20:  # If obstacle within 20cm
                    self.drive.turn(90)  # Turn right
                    wait_for_seconds(0.5)
                else:
                    self.drive.move_forward(50)  # Move forward at 50% speed

                wait_for_seconds(0.1)

            # Stop all motors
            self.drive.stop()
            self.display.show_message("Done!", 2)

        except Exception as e:
            self.display.show_message("Error!", 2)
            Speaker.play_sound('Error')
            raise e

def main():
    """Main function to run the robot."""
    robot = Robot()
    robot.run_main_program()

if __name__ == "__main__":
    main()