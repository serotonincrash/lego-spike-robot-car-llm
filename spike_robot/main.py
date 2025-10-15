#!/usr/bin/env python3
"""
LEGO SPIKE Car Project - Main Program
This is the main entry point for the robot car program.
Run this file to start the robot's obstacle avoidance behavior.
"""

# LEGO SPIKE imports - correct component names for 2025
import motor
import distance_sensor
import color_sensor
import color
from hub import port, light_matrix, sound
import time
import runloop

# Import our custom modules
from config.settings import RobotConfig
from modules.drive_train import DriveTrain
from modules.sensors import CarSensors
from modules.display import DisplayManager

# Main Robot Class
class Robot:
    def __init__(self):
        """Initialize the robot with all components."""
        self.config = RobotConfig()

        # Initialize robot components
        self.drive = DriveTrain(self.config)
        self.sensors = CarSensors(self.config)
        self.display = DisplayManager()

        # Display startup message
        self.display.show_message("Robot Ready!", 2)

        # Show battery level if enabled
        # if self.config.SHOW_BATTERY_STARTUP:
        #    self.display.show_battery_level()

    async def run_main_program(self):
        """Main robot program logic with obstacle avoidance."""
        try:
            self.display.show_message("Starting...", 1)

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
                    self.display.show_arrow('right')
                    self.display.play_sound('Collision')

                    # Stop and turn to avoid obstacle
                    self.drive.stop()
                    time.sleep_ms(200)

                    # Turn right 90 degrees
                    await self.drive.turn(90, self.config.TURN_SPEED)
                    time.sleep_ms(300)

                    # Move forward past the obstacle
                    await self.drive.move_forward(speed=60, distance=20)

                    # Turn left 90 degrees to get back on original course
                    await self.drive.turn(-90, self.config.TURN_SPEED)
                    time.sleep_ms(300)
                else:
                    # No obstacle, move forward in short bursts
                    self.display.show_arrow('up')
                    await self.drive.move_forward(speed=self.config.DEFAULT_SPEED, distance=10)

                time.sleep_ms(int(self.config.MAIN_LOOP_DELAY * 1000))

            # Stop all motors
            self.drive.stop()
            self.display.show_message("Done!", 2)
        except Exception as e:
            self.display.show_message("Error!", 2)
            self.drive.stop()
            raise e

    async def run_line_following_demo(self):
        """Demo program for line following (if you have a line track)."""
        try:
            self.display.show_message("Line Follow", 2)

            start_time = time.ticks_ms()
            max_time_ms = self.config.MAX_RUN_TIME * 1000
            while time.ticks_diff(time.ticks_ms(), start_time) < max_time_ms:
                light_value = self.sensors.get_reflected_light()

                if light_value is None:
                    self.display.show_message("No Color!", 1)
                    break

                # Simple line following logic
                if self.sensors.is_on_line(self.config.LINE_THRESHOLD):
                    # On the line, go straight
                    self.display.set_pixel(2, 2, 100)  # Center pixel
                elif self.sensors.is_off_track(self.config.OFF_TRACK_THRESHOLD):
                    # Way off track, stop and turn
                    self.drive.stop()
                    self.display.set_pixel(2, 2, 0)
                    await self.drive.turn(45, 20)
                else:
                    # Slightly off line, correct course
                    await self.drive.pivot_turn(15, 25)

                time.sleep_ms(100)

            self.drive.stop()
            self.display.show_message("Done!", 2)

        except Exception as e:
            self.display.show_message("Error!", 2)
            self.drive.stop()
            raise e

# Main function to run the robot
async def main():
    """Main function to run the robot."""
    robot = Robot()

    # Choose which program to run:
    await robot.run_main_program()        # Obstacle avoidance
    # await robot.run_line_following_demo()  # Line following (uncomment to use)

    # For testing individual components:
    # await robot.drive.move_forward(50, distance=20)
    # await robot.drive.turn(90)
    # robot.drive.stop()

# Run the main program using runloop
runloop.run(main())