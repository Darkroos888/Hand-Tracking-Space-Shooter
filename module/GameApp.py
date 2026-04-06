import pymunk
import pygame 
import sys

class GameApp:
    def __init__(self, width=800, height=600, title="Pygame App", bg_color=(0,0,0)):
        """
        Initializes the Pygame application.

        :param width: int, window width.
        :param height: int, window height.
        :param title: str, window title.
        :param bg_color: tuple, background color in RGB format.
        """
        pygame.init()
        self.width = width
        self.height = height
        self.title = title
        self.bg_color = bg_color
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.title)
        self.clock = pygame.time.Clock()
        self.running = True

    def handle_events(self):
        """
        Handles Pygame events
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def update(self):
        """
        Updates game logic. Override this method in subclasses.
        """
        pass

    def draw(self):
        """
        Draws on screen. Override this method in subclasses.
        """
        self.screen.fill(self.bg_color)
    
    def run(self, fps=60):
        """
        Main application loop.

        :param fps: int, frames per second.
        """
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(fps)
        self.quit()
    
    def quit(self):
        """
        Cleans up resources and closes Pygame
        """
        pygame.quit()
        sys.exit()

class PhysicsObject:
    def __init__(self, space, position, size, mass=1, color=(255, 0, 0), gravity=(0, 1000), elasticity=0.9):
        """
        Base class for physical objects in Pymunk and Pygame

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x,y).
        :param size: int or tuple, object size.
        :param mass: float, object mass
        :param color: tuple, object color in RGB format
        :param gravity: tuple, gravity applied to the object (x, y)
        :param elasticity: float, object elasticity (0.0 to 1.0)
        """ 
        self.space = space
        self.position = position
        self.size = size
        self.mass = mass
        self.color = color
        self.gravity = gravity
        self.elasticity = elasticity
        self.body = None
        self.shape = None

    def apply_gravity(self):
        """
        Applies gravity to the object.
        """
        self.body.apply_force_at_local_point(self.gravity)

    def draw(self, screen):
        """
        Draws the object on screen. This method must be overridden by subclasses.

        :param screen: pygame.Surface, surface where the object is drawn.
        """
        raise NotImplementedError("This method must be overridden by subclasses")

class CircleObject(PhysicsObject):
    def __init__(self, space, position, radius, mass=1, color=(255, 0, 0), gravity=(0, 1000), elasticity=0.9):
        """
        Initializes a circular object.

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x, y).
        :param radius: int, circle radius.
        :param mass: float, object mass.
        :param color: tuple, object color in RGB format.
        :param gravity: tuple, gravity applied to the object (x, y).
        :param elasticity: float, object elasticity (0.0 to 1.0).
        """
        super().__init__(space, position, radius, mass, color, gravity, elasticity)
        self.create_object()

    def create_object(self):
        """
        Creates the physical object in the simulation space.
        """
        self.body = pymunk.Body(self.mass, pymunk.moment_for_circle(self.mass, 0, self.size))
        self.shape = pymunk.Circle(self.body, self.size)
        self.body.position = self.position
        self.shape.elasticity = self.elasticity
        self.space.add(self.body, self.shape)

    def draw(self, screen):
        """
        Draws the circular object on screen.

        :param screen: pygame.Surface, surface where the object is drawn.
        """
        pygame.draw.circle(screen, self.color, (int(self.body.position.x), int(self.body.position.y)), self.size)

class RectObject(PhysicsObject):
    def __init__(self, space, position, size, mass=1, color=(255, 0, 0), gravity=(0, 1000), elasticity=0.9):
        """
        Initializes a rectangular object.

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x, y).
        :param size: tuple, object size (width, height).
        :param mass: float, object mass.
        :param color: tuple, object color in RGB format.
        :param gravity: tuple, gravity applied to the object (x, y).
        :param elasticity: float, object elasticity (0.0 to 1.0).
        """
        super().__init__(space, position, size, mass, color, gravity, elasticity)
        self.create_object()

    def create_object(self):
        """
        Creates the physical object in the simulation space.
        """
        width, height = self.size
        self.body = pymunk.Body(self.mass, pymunk.moment_for_box(self.mass, (width, height)))
        self.shape = pymunk.Poly.create_box(self.body, (width, height))
        self.body.position = self.position
        self.shape.elasticity = self.elasticity
        self.shape.collision_type = 1  # Collision type
        self.space.add(self.body, self.shape)

    def draw(self, screen):
        """
        Draws the rectangular object on screen.

        :param screen: pygame.Surface, surface where the object is drawn.
        """
        vertices = self.shape.get_vertices()
        points = [(int(self.body.position.x + v.rotated(self.body.angle).x), int(self.body.position.y + v.rotated(self.body.angle).y)) for v in vertices]
        pygame.draw.polygon(screen, self.color, points)

class TriangleObject(PhysicsObject):
    def __init__(self, space, position, size, mass=1, color=(255, 0, 0), gravity=(0, 1000), elasticity=0.9):
        """
        Initializes a triangular object.

        :param space: pymunk.Space, the space where the object will exist.
        :param position: tuple, initial position (x, y).
        :param size: tuple, object size (base, height).
        :param mass: float, object mass.
        :param color: tuple, object color in RGB format.
        :param gravity: tuple, gravity applied to the object (x, y).
        :param elasticity: float, object elasticity (0.0 to 1.0).
        """
        super().__init__(space, position, size, mass, color, gravity, elasticity)
        self.create_object()

    def create_object(self):
        """
        Creates the physical object in the simulation space.
        """
        base, height = self.size
        points = [(-base/2, height/2), (base/2, height/2), (0, -height/2)]
        self.body = pymunk.Body(self.mass, pymunk.moment_for_poly(self.mass, points))
        self.shape = pymunk.Poly(self.body, points)
        self.body.position = self.position
        self.shape.elasticity = self.elasticity
        self.shape.collision_type = 1  # Collision type
        self.space.add(self.body, self.shape)

    def draw(self, screen):
        """
        Draws the triangular object on screen.

        :param screen: pygame.Surface, surface where the object is drawn.
        """
        vertices = self.shape.get_vertices()
        points = [(int(self.body.position.x + v.rotated(self.body.angle).x), int(self.body.position.y + v.rotated(self.body.angle).y)) for v in vertices]
        pygame.draw.polygon(screen, self.color, points)

class Boundary:
    def __init__(self, space, width, height):
        """
        Creates boundaries around the window perimeter.

        :param space: pymunk.Space, the space where the object will exist.
        :param width: int, window width.
        :param height: int, window height.
        """
        self.space = space
        self.width = width
        self.height = height
        self.create_boundary()

    def create_boundary(self):
        """
        Creates perimeter segments.
        """
        thickness = 10
        segments = [
            pymunk.Segment(self.space.static_body, (0, 0), (self.width, 0), thickness),  # Bottom edge
            pymunk.Segment(self.space.static_body, (0, self.height), (self.width, self.height), thickness),  # Top edge
            pymunk.Segment(self.space.static_body, (0, 0), (0, self.height), thickness),  # Left edge
            pymunk.Segment(self.space.static_body, (self.width, 0), (self.width, self.height), thickness)  # Right edge
        ]
        for segment in segments:
            segment.elasticity = 0.9
            self.space.add(segment)

class PhysicsApp:
    def __init__(self, width=800, height=600, title="Physics App", bg_color=(0,0,0), create_boundary=True):
        """
        Initializes the Pygame application with Pymunk.

        :param width: int, window width.
        :param height: int, window height.
        :param title: str, window title.
        :param bg_color: tuple, background color in RGB format.
        :param create_boundary: bool, indicates whether perimeter boundaries should be created.
        """
        self.game = GameApp(width, height, title, bg_color)
        self.space = pymunk.Space()
        self.space.gravity = (0, 0)  # Global gravity disabled
        self.objects = []
        if create_boundary:
            self.boundary = Boundary(self.space, width, height)  # Create perimeter boundaries
        try:
            self.background_image = pygame.image.load("data/background.jpg")
            self.background_image = pygame.transform.scale(self.background_image, (width, height))
        except pygame.error as e:
            print(f"Error loading background image: {e}")
            self.background_image = None

    def handle_events(self):
        """
        Handles Pygame events
        """
        self.game.handle_events()

    def update(self):
        """
        Updates game logic
        """
        for obj in self.objects:
            obj.apply_gravity()
            # Remove rectangle if it reaches the window edge
            if isinstance(obj, RectObject):
                if obj.body.position.x < 0 or obj.body.position.x > self.game.width or obj.body.position.y < 0 or obj.body.position.y > self.game.height:
                    self.space.remove(obj.body, obj.shape)
                    self.objects.remove(obj)
        self.space.step(1/60.0)

    def draw(self):
        """
        Draws on screen
        """
        if self.background_image:
            self.game.screen.blit(self.background_image, (0, 0))
        else:
            self.game.screen.fill(self.game.bg_color)
        for obj in self.objects:
            obj.draw(self.game.screen)
        pygame.display.flip()

    def run(self, fps=60):
        """
        Main application loop.

        :param fps: int, frames per second.
        """
        while self.game.running:
            self.handle_events()
            self.update()
            self.draw()
            self.game.clock.tick(fps)
        self.quit()

    def quit(self):
        """
        Cleans up resources and closes Pygame
        """
        self.game.quit()