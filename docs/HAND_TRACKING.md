# Hand Tracking Gestures and Control

This project uses **MediaPipe Hands** to control the game. Below is a detailed explanation of the hand tracking and gesture recognition.

## Landmarks Used

MediaPipe detects 21 hand landmarks (0 to 20). The landmarks used in this project are:
- **0 - Wrist**: Used as the base point for movement and rotation calculation.
- **4 - Thumb tip**: Used for "pinch" gesture detection to fire bullets.
- **8 - Index finger tip**: Used for "pinch" gesture detection.
- **12 - Middle finger tip**: Used with landmark 0 to calculate the tilt angle of the hand.

## Shooting Logic

Shooting is controlled by a "pinch" gesture. The game calculates the Euclidean distance between the **Thumb Tip (4)** and the **Index Finger Tip (8)**.
- **Trigger**: When the distance is less than 20 pixels, a "pinch" is detected, and a bullet is fired.
- **Cooldown**: To prevent firing multiple bullets in a single frame, a `can_shoot` flag is used. The player must separate their fingers (distance > 20 pixels) to reset the flag.

## Movement Logic

The ship's **horizontal position (X)** is directly mapped to the **Wrist (landmark 0)** X-coordinate. This allows for smooth lateral movement of the ship.
The Y position of the ship is fixed at the bottom of the screen.

## Aiming and Rotation Logic

The ship's **rotation angle** is calculated using the vector from the **Wrist (0)** to the **Middle Finger Tip (12)**:
```python
angle = math.atan2(y12 - y0, x12 - x0)
self.ship.body.angle = angle + (math.pi / 2)
```
This enables the player to aim the ship's bullets by tilting their hand left or right.
