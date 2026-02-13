import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def shoot(self):
        # Check if the "cooldown valve" is open
        if self.timer > 0:
            return  # Exit early, don't shoot!

        # If we made it here, timer is <= 0, so reset it and fire!
        self.timer = PLAYER_SHOOT_COOLDOWN

        new_shot = Shot(self.position.x, self.position.y)
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
