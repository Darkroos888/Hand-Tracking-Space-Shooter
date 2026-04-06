import pymunk
import math
import pygame
from module.GameApp import GameApp, PhysicsApp, CircleObject, TriangleObject, RectObject
from module.HandMapper import HandMapper
import cv2

class Enemy(RectObject):
    def __init__(self, space, position, size, image_path, mass=1, color=(0, 0, 255), gravity=(0, 0), elasticity=0.9, collision_type=2):
        """
        Initializes an Enemy object.

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x, y).
        :param size: tuple, object size (width, height).
        :param image_path: str, path to the enemy image.
        :param mass: float, object mass.
        :param color: tuple, object color in RGB format.
        :param gravity: tuple, gravity applied to the object (x, y).
        :param elasticity: float, object elasticity (0.0 to 1.0).
        """

        super().__init__(space, position, size, mass, color, gravity, elasticity)
        self.image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(self.image, (size[0], size[1]))
        self.create_object()

    def create_object(self):
        """
        Creates the physics object in the simulation space.
        """
        base, height = self.size
        points = [(-base/2, height/2), (base/2, height/2), (0, -height/2)]
        self.body = pymunk.Body(self.mass, pymunk.moment_for_poly(self.mass, points))
        self.shape = pymunk.Poly(self.body, points)
        self.body.position = self.position
        self.shape.elasticity = self.elasticity
        self.shape.collision_type = 2  # Collision type for the enemy
        self.space.add(self.body, self.shape)

    def draw(self, screen):
        """
        Draws the enemy on the screen.

        :param screen: pygame.Surface, surface where the object is drawn.
        """
        # Get current position and angle
        x, y = self.body.position
        angle = self.body.angle
        # Get the rotated image rect and adjust its position
        rect = self.image.get_rect(center=(x, y))
        # Draw the image on the screen
        screen.blit(self.image, rect.topleft)

class Ship(TriangleObject):
    def __init__(self, space, position, size, image_path, mass=1, color=(255, 0, 0), gravity=(0, 0), elasticity=0.9):
        """
        Initializes a Ship object.

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x, y).
        :param size: tuple, object size (width, height).
        :param image_path: str, path to the ship image.
        :param mass: float, object mass.
        :param color: tuple, object color in RGB format.
        :param gravity: tuple, gravity applied to the object (x, y).
        :param elasticity: float, object elasticity (0.0 to 1.0).
        """

        super().__init__(space, position, size, mass, color, gravity, elasticity)
        self.image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(self.image, (size[0], size[1]))
        self.create_object()
        self.can_shoot = True  # Flag to control shooting

    def create_object(self):
        base, height = self.size
        points = [(-base/2, height/2), (base/2, height/2), (0, -height/2)]
        self.body = pymunk.Body(self.mass, pymunk.moment_for_poly(self.mass, points))
        self.shape = pymunk.Poly(self.body, points)
        self.body.position = self.position
        self.shape.elasticity = self.elasticity
        self.shape.collision_type = 3  # Collision type for the ship
        self.space.add(self.body, self.shape)

    def draw(self, screen):
        # Get position and angle
        x, y = self.body.position
        angle = self.body.angle
        # Rotate image
        rotated_image = pygame.transform.rotate(self.image, -math.degrees(angle))
        # Get rotated image rect and adjust position
        rect = rotated_image.get_rect(center=(x, y))
        # Draw image on screen
        screen.blit(rotated_image, rect.topleft)

    def shoot(self):
        if self.can_shoot:
            return Bullet(self.space, self.get_tip_position(), self.body.angle - (math.pi / 2))
        return None

    def get_tip_position(self):
        angle = self.body.angle - (math.pi / 2)  # Triangle angle plus 90 degrees
        tip_offset = (self.size[1] / 2) + 10  # Half of triangle height plus a small offset
        tip_x = self.body.position.x + tip_offset * math.cos(angle)
        tip_y = self.body.position.y + tip_offset * math.sin(angle)
        return (tip_x, tip_y)

class Bullet(RectObject):
    def __init__(self, space, position, angle, size=(30, 10), speed=500, mass=1, color=(0, 255, 0), gravity=(0, 0), elasticity=0.9):
        super().__init__(space, position, size, mass, color, gravity, elasticity)
        self.body.angle = angle
        self.body.velocity = (speed * math.cos(angle), speed * math.sin(angle))
        self.shape.collision_type = 1  # Collision type for bullets

    def update(self):
        # Update bullet tilt to match its movement direction
        vx, vy = self.body.velocity
        self.body.angle = math.atan2(vy, vx)

class MyApp(PhysicsApp):
    def __init__(self):
        super().__init__(width=800, height=600, title="My Physics App", bg_color=(255, 255, 255), create_boundary=False)
        self.hand_mapper = HandMapper()
        self.capture = cv2.VideoCapture(0, cv2.CAP_V4L2) # 0 is integrated webcam, 1 is external
        self.create_ship()
        self.create_enemies()
        self.setup_collision_handlers()
        self.all_enemies_destroyed = False  # Variable to track if all enemies are defeated

    def create_ship(self):
        position = (400 , 550)  # Initial ship position
        size = (50, 50)  # Ship size (base, height)
        image_path = "data/user.png"
        self.ship = Ship(self.space, position, size, image_path)
        self.objects.append(self.ship)

    def create_enemy(self):
        position = (400, 100)  # Initial enemy position
        size = (50, 50)  # Enemy size (base, height)
        image_path = "data/enemy.png"
        self.enemy = Enemy(self.space, position, size, image_path)
        self.enemy.body.angle = math.pi  # Rotate enemy 180 degrees
        self.objects.append(self.enemy)

    def create_enemies(self):
        rows = 3
        cols = 6
        spacing = 100
        size = (50, 50)  # Enemy size (base, height)
        image_path = "data/enemy.png"

        # Calculate initial position to center columns
        total_width = (cols - 1) * spacing
        start_x = (self.game.width - total_width) // 2
        start_y = 50  # Adjust Y position to be at the top

        for row in range(rows):
            for col in range(cols):
                position = (start_x + col * spacing, start_y + row * spacing)
                enemy = Enemy(self.space, position, size, image_path)
                enemy.body.angle = math.pi  # Rotate enemy 180 degrees
                self.objects.append(enemy)

    def setup_collision_handlers(self):
        self.space.on_collision(1, 2, begin=self.handle_bullet_enemy_collision)

    def handle_bullet_enemy_collision(self, arbiter, space, data):
        bullet_shape, enemy_shape = arbiter.shapes
        bullet_body, enemy_body = bullet_shape.body, enemy_shape.body

        # Remove enemy and bullet from space and object list
        self.space.remove(enemy_body, enemy_shape)
        self.space.remove(bullet_body, bullet_shape)
        self.objects = [obj for obj in self.objects if obj.body != enemy_body and obj.body != bullet_body]

        # Check if all enemies have been destroyed
        self.all_enemies_destroyed = all(not isinstance(obj, Enemy) for obj in self.objects)

        arbiter.process_collision = False 
        return False   # Return False so Pymunk doesn't process the collision

    def update_ship(self, landmarks):
        if len(landmarks) >= 10:
            x0, y0 = landmarks[0][1] * self.game.width, landmarks[0][2] * self.game.height
            self.ship.body.position = (x0, self.ship.body.position.y)  # Move ship on X axis

            x12, y12 = landmarks[12][1] * self.game.width, landmarks[12][2] * self.game.height
            angle = math.atan2(y12 - y0, x12 - x0)
            self.ship.body.angle = angle + (math.pi / 2)  # Adjust ship angle

            # Detect collision between points 8 and 4
            x4, y4 = landmarks[4][1] * self.game.width, landmarks[4][2] * self.game.height
            x8, y8 = landmarks[8][1] * self.game.width, landmarks[8][2] * self.game.height
            distance = math.hypot(x8 - x4, y8 - y4)
            if distance < 20 and self.ship.can_shoot:  # Distance threshold for collision
                bullet = self.ship.shoot()
                if bullet:
                    self.objects.append(bullet)
                self.ship.can_shoot = False  # Disable shooting until points separate
            elif distance >= 20:
                self.ship.can_shoot = True  # Enable shooting when points separate

    def update(self):
        ret, frame = self.capture.read()
        if ret:
            frame = cv2.flip(frame, 1)
            frame, landmarks = self.hand_mapper.process_frame(frame)
            self.update_ship(landmarks)

            cv2.imshow("Hand Tracking", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                self.running = False

        super().update()

    def draw(self):
        self.game.screen.blit(self.background_image, (0, 0))  # Draw background image
        for obj in self.objects:
            obj.draw(self.game.screen)

        if self.all_enemies_destroyed:
            font = pygame.font.SysFont(None, 55)
            text = font.render("All enemies defeated!", True, (77, 16, 117))
            self.game.screen.blit(text, (self.game.width // 2 - text.get_width() // 2, self.game.height // 2 - text.get_height() // 2))
        
        pygame.display.flip()

    def quit(self):
        self.capture.release()
        cv2.destroyAllWindows()
        self.hand_mapper.close()
        super().quit()

if __name__ == "__main__":
    app = MyApp()
    app.run()