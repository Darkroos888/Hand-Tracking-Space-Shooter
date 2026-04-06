# Physics Simulation with Pymunk

The game uses **Pymunk** for 2D physics simulation, enabling realistic movement and collision detection.

## Key Features

- **2D Physics Space**: A `pymunk.Space` object handles all physical interactions.
- **Dynamic Objects**: Game objects (ship, enemies, and bullets) are physical bodies with mass, inertia, and shapes.
- **Collision Handling**: Custom collision handlers are used to define what happens when two objects collide.

## Collision Types

Each object type is assigned a specific `collision_type` to differentiate them in the physics engine:
- **Bullet**: `collision_type = 1`
- **Enemy**: `collision_type = 2`
- **Ship**: `collision_type = 3`

### Bullet-Enemy Collision

We use a collision handler to detect when a bullet hits an enemy:
```python
self.space.on_collision(1, 2, begin=self.handle_bullet_enemy_collision)
```
When this collision is detected:
1.  Both the bullet and enemy are removed from the physics space.
2.  The bullet and enemy are removed from the game's object list.
3.  The game checks if any enemies remain.

## Object Initialization

All game objects inherit from `PhysicsObject`. They are initialized with:
- **Mass**: Determines how the object responds to forces.
- **Moment of Inertia**: Calculated automatically for basic shapes (circle, box, polygon).
- **Elasticity**: Defines how "bouncy" the object is.
- **Velocity**: Bullets are given an initial velocity based on the ship's angle.
