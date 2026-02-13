import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    # ADD THIS METHOD HERE:
    def collides_with(self, other):
        # Calculate distance between centers
        distance = self.position.distance_to(other.position)
        # Collision occurs if distance is less than sum of radii
        return distance <= (self.radius + other.radius)

    def draw(self, screen):
        pass

    def update(self, dt):
        pass
