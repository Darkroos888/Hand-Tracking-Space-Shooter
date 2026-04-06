# Project Architecture

This project follows an object-oriented design using Pygame for rendering and Pymunk for physics simulation. Hand tracking is integrated via MediaPipe.

## Core Modules

### 1. `main.py`
This is the entry point of the game. It defines the main game logic and specialized game objects:
- **`MyApp`**: Inherits from `PhysicsApp`. Manages the game loop, object creation, collision handling, and integrates hand tracking.
- **`Ship(TriangleObject)`**: Represents the player's ship. Controlled by hand landmarks for movement and shooting.
- **`Enemy(RectObject)`**: Represents enemy units that need to be destroyed.
- **`Bullet(RectObject)`**: Represents projectiles fired by the ship.

### 2. `module/GameApp.py`
Contains base classes for the application structure:
- **`GameApp`**: A boilerplate Pygame wrapper for managing the screen, clock, and basic events.
- **`PhysicsApp`**: Extends `GameApp` to include a Pymunk `Space` for physics simulation. Manages physical objects and updates.
- **`PhysicsObject` (and subclasses like `CircleObject`, `RectObject`, `TriangleObject`)**: Provides a unified interface for objects that exist in both the Pymunk physics world and the Pygame rendering world.

### 3. `module/HandMapper.py`
A wrapper around the **MediaPipe Hands** solution.
- **`HandMapper`**: Handles initialization of the MediaPipe hand tracking model and processes camera frames to extract landmark coordinates.

## Data Flow

1.  **Input Acquisition**: `cv2.VideoCapture` captures frames from the webcam.
2.  **Hand Tracking**: `HandMapper.process_frame` detects hands and returns a list of 2D coordinates for 21 hand landmarks.
3.  **Game Logic Update**: `MyApp.update_ship` uses these landmarks to:
    - Set the ship's X position based on the palm base (landmark 0).
    - Set the ship's rotation based on the vector between landmark 0 and landmark 12 (middle finger tip).
    - Trigger shooting if the distance between landmark 4 (thumb tip) and landmark 8 (index finger tip) falls below a threshold (the "pinch" gesture).
4.  **Physics Simulation**: `Pymunk` updates the positions and velocities of all objects based on forces and collisions.
5.  **Rendering**: `Pygame` draws the background and all active objects on the screen.
