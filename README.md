# Intelligent Interface - Hand Tracking Space Shooter

This project is a *Space Shooter* game controlled by hand gestures using a webcam. It uses **MediaPipe** for hand tracking, **Pygame** for visualization, and **Pymunk** for physics simulation.

## Gameplay Demonstration

Here is a preview of the game and how the hand tracking works:

![Game Preview](docs/demo_gameplay.GIF)

*Example of hand tracking and shooting mechanics.*

| Player Ship | Enemy Units |
| :---: | :---: |
| ![Player](data/user.png) | ![Enemy](data/enemy.png) |


## Prerequisites

Ensure you have the following installed on your system:
- **Python 3.10 or higher**
- A connected webcam.

## Installation

Follow these steps to set up the environment and run the project:

### 1. Clone or download the repository
Navigate to the project folder:
```bash
cd Handplay
```

### 2. Create a virtual environment
It is recommended to use a virtual environment to keep dependencies isolated:
```bash
python3 -m venv venv
```

### 3. Activate the virtual environment
- **On Linux/macOS:**
  ```bash
  source venv/bin/activate
  ```
- **On Windows:**
  ```bash
  venv\Scripts\activate
  ```

### 4. Install dependencies
Install all necessary libraries using the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

*(Note: The main libraries are `mediapipe`, `pygame`, `pymunk`, and `opencv-python`)*.

## How to Run the Game

Once the virtual environment is activated and dependencies are installed, launch the game with:
```bash
python3 main.py
```

## Game Controls

The game is controlled entirely with **hand gestures**:

- **Lateral Movement:** Move your hand left and right in front of the camera to move the ship.
- **Tilting:** Tilt your hand to rotate the ship and aim in different directions.
- **Shooting:** Bring your thumb and index finger tips together ("pinch" gesture) to fire a bullet. Separate them to shoot again.
- **Quit:** Press the `q` key in the camera window or close the Pygame window.

## Documentation

Detailed documentation can be found in the `docs/` folder:
- [Project Architecture](docs/ARCHITECTURE.md): Overview of class structure and data flow.
- [Hand Tracking Controls](docs/HAND_TRACKING.md): Detailed explanation of hand gestures and landmarks.
- [Physics Simulation](docs/PHYSICS.md): Information about the Pymunk integration and collisions.

---
**Developed for:** Universidad de La Laguna - SISTEMAS DE INTERACCIÓN PERSONA-COMPUTADOR
