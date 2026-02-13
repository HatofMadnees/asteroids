import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
            pygame.draw.circle(screen, ASTEROID_COLOR, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

        # Asteroid Wrap
        if self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius
        elif self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius

        if self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius
        elif self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius

    def split(self):
        # 1. Kill the current asteroid regardless of size
        self.kill()

        # 2. If it's a small one, we're done (the valve is closed)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3. Log the split for the Legacy Agent
        log_event("asteroid_split")

        # 4. Math for the "Explosion"
        random_angle = random.uniform(20, 50)

        # Create two new paths by rotating the current velocity
        new_vel1 = self.velocity.rotate(random_angle)
        new_vel2 = self.velocity.rotate(-random_angle)

        # Calculate the new, smaller size
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 5. Spawn the "Child" Asteroids
        # They inherit the current position but get new trajectories
        child1 = Asteroid(self.position.x, self.position.y, new_radius)
        child1.velocity = new_vel1 * 1.2  # Pressure boost!

        child2 = Asteroid(self.position.x, self.position.y, new_radius)
        child2.velocity = new_vel2 * 1.2
