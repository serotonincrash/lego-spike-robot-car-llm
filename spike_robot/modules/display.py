"""
Display module for managing hub display and user feedback.
"""

from hub import light_matrix, sound
import time

class DisplayManager:
    def __init__(self):
        """
        Initialize display manager.
        """
        self.light_matrix = light_matrix

    async def show_message(self, message, duration=2):
        """
        Show a message on the hub display.

        Args:
            message (str): Message to display
            duration (int): Duration in seconds to show message
        """
        # Note: write() is awaitable, but we'll call it without await for simplicity
        await light_matrix.write(message)
        if duration > 0:
            time.sleep_ms(int(duration * 1000))

    def show_image(self, image_name):
        """
        Show a pre-defined image on the display.

        Args:
            image_name (str): Name of the image to show
        """
        light_matrix.show_image(image_name)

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
        light_matrix.off()

    def play_sound(self, sound_name):
        """
        Play a sound effect.

        Args:
            sound_name (str): Name of the sound to play
        """
        # Use beep for simple sound effects
        if sound_name == 'Start':
            sound.beep(880, 200)  # High pitch beep for start
        elif sound_name == 'Collision':
            sound.beep(220, 500)  # Low pitch beep for collision
        elif sound_name == 'Tada':
            sound.beep(523, 150)  # Medium-high pitch for success
        elif sound_name == 'Error':
            sound.beep(110, 1000)  # Very low pitch for error
        else:
            sound.beep(440, 300)  # Default beep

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