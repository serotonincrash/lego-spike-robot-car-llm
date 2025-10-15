"""
Display module for managing hub display and user feedback.
"""

from spike import LightMatrix, Speaker
from spike.control import wait_for_seconds

class DisplayManager:
    def __init__(self, hub):
        """
        Initialize display manager.

        Args:
            hub: PrimeHub object
        """
        self.hub = hub
        self.light_matrix = LightMatrix()
        self.speaker = Speaker()

    def show_message(self, message, duration=2):
        """
        Show a message on the hub display.

        Args:
            message (str): Message to display
            duration (int): Duration in seconds to show message
        """
        self.light_matrix.show_message(message)
        if duration > 0:
            wait_for_seconds(duration)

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
        self.speaker.play_sound(sound_name)

    def beep(self, frequency=440, duration=0.1):
        """
        Play a beep sound.

        Args:
            frequency (int): Frequency in Hz
            duration (float): Duration in seconds
        """
        self.speaker.beep(frequency, duration)

    def show_battery_level(self):
        """Display current battery level."""
        battery_level = self.hub.battery.capacity_left()
        self.show_message(f"Battery: {battery_level}%")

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