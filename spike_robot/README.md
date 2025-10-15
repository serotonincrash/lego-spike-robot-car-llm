# LEGO SPIKE Car Project

A modular Python project for building and programming a LEGO SPIKE robot car.

## Project Structure

```
spike_robot/
├── main.py                 # Main program entry point
├── modules/                # Robot component modules
│   ├── __init__.py
│   ├── drive_train.py      # Motor and movement control
│   ├── sensors.py          # Sensor management (car-focused)
│   └── display.py          # Display and feedback
├── config/                 # Configuration settings
│   ├── __init__.py
│   └── settings.py         # Robot hardware and behavior settings
└── README.md              # This file
```

## Hardware Setup

### Required Components:
- LEGO SPIKE Prime Hub
- 2 Large Motors (for wheels)
- 1 Distance Sensor (front-facing)
- 1 Color Sensor (for line following)
- Wheels and building materials

### Port Configuration (default):
- Left Motor: Port E
- Right Motor: Port F
- Distance Sensor: Port A
- Color Sensor: Port B

*Modify `config/settings.py` if you use different ports.*

## Features

### Drive Train (`modules/drive_train.py`)
- Forward/backward movement with distance control
- Turning and pivot turns
- Speed control
- Automatic motor stopping

### Car Sensors (`modules/sensors.py`)
- Obstacle detection using distance sensor
- Line following capabilities with color sensor
- Surface detection

### Display Management (`modules/display.py`)
- Text and image display
- Visual indicators (arrows, patterns)
- Sound effects and beeps
- Battery level display

## Getting Started

1. **Build your car** using LEGO SPIKE components
2. **Connect sensors and motors** according to the port configuration
3. **Upload the code** to your SPIKE hub (see Installation Instructions below)
4. **Run `main.py`** to start the robot

## Installation Instructions

### Method 1: SPIKE App (Recommended)

1. **Open the SPIKE App** on your tablet or computer
2. **Create a New Project**:
   - Click "Create" → "Python Project"
   - Give your project a name (e.g., "Spike Car")
3. **Import the Code**:
   - Open the Python editor in the SPIKE App
   - **Option A**: Copy and paste each file into separate Python tabs
   - **Option B**: Use the import feature if available
4. **File Organization**:
   - Create tabs for each module: `drive_train.py`, `sensors.py`, `display.py`, `settings.py`
   - Main code goes in the main `__main__` tab or `main.py` tab
5. **Verify Connections**:
   - Check that all modules can be imported
   - Make sure there are no import errors

### Method 2: USB/Cable Transfer

1. **Connect SPIKE Hub** to your computer via USB cable
2. **Open SPIKE App** on your computer
3. **Create Project** as described in Method 1
4. **Copy Files**:
   - Open each Python file from your project
   - Copy the content into corresponding tabs in the SPIKE App
5. **Sync** the project to your hub

### Method 3: Bluetooth Transfer

1. **Enable Bluetooth** on both your device and SPIKE Hub
2. **Pair** your device with the SPIKE Hub through the SPIKE App
3. **Create Project** in the SPIKE App
4. **Transfer Code**:
   - Copy each file into appropriate tabs
   - The project will sync automatically via Bluetooth

### File Upload Order

Upload files in this order to avoid import errors:

1. `config/settings.py` - Configuration settings
2. `modules/drive_train.py` - Motor control module
3. `modules/sensors.py` - Sensor module
4. `modules/display.py` - Display module
5. `main.py` - Main program

### Important Notes

- **No pip install needed**: The `spike` module is built into the SPIKE firmware
- **Import paths**: The SPIKE environment may require adjusting import statements. If you get import errors, try:
  - Moving all code into a single file initially
  - Using relative imports: `from .modules import drive_train`
- **File size limits**: SPIKE has file size limits, keep code concise
- **Testing**: Test each module individually before running the full program

### Troubleshooting

- **Import Error**: Try combining all modules into one file first
- **Sensor Not Found**: Check port assignments in `settings.py`
- **Motor Not Working**: Verify motor connections and port configuration
- **Program Crashes**: Check the SPIKE App console for error messages

### Running the Program

1. **Select** the `main.py` tab in the SPIKE App
2. **Click** the Play button (▶) in the SPIKE App
3. **Watch** the hub display for startup messages
4. **Interact** with your robot - it should start moving and avoiding obstacles

## Usage Examples

### Basic Movement:
```python
from spike_robot.main import Robot

robot = Robot()
robot.drive.move_forward(50, distance=20)  # Move 20cm at 50% speed
robot.drive.turn(90)  # Turn 90 degrees right
robot.drive.stop()
```

### Obstacle Avoidance:
```python
while robot.sensors.is_obstacle_ahead(threshold_cm=30):
    robot.drive.turn(-45)  # Turn left
    robot.drive.move_forward(30, distance=10)
```

### Line Following:
```python
if robot.sensors.is_on_line():
    robot.drive.move_forward(40)
else:
    robot.drive.turn(10)  # Small correction
```

## Configuration

Edit `config/settings.py` to customize:
- Motor ports
- Sensor ports
- Movement speeds
- Physical dimensions (wheel size, wheelbase)
- Sensor thresholds
- Program timing

## Project Structure Benefits

1. **Modular Design**: Each component is separate and reusable
2. **Easy Configuration**: All settings in one place
3. **Car-Focused**: Sensors and behaviors optimized for vehicle projects
4. **Extensible**: Easy to add new features or sensors

## Customization Ideas

- Add ultrasonic sensors for better obstacle detection
- Implement different driving modes (autonomous, remote control)
- Add LED light effects
- Create multiple programs (racing, maze solving, etc.)