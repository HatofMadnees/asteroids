import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *

class Player(CircleShape):
    def __init__(self, x, y, shoot_sound):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        self.speed = 0
        self.shoot_sound = shoot_sound # Store the "Trigger" sound

    # 1. The Visual Blueprint
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # 2. The Drawing Logic
    def draw(self, screen):
            pygame.draw.polygon(screen, PLAYER_COLOR, self.triangle(), LINE_WIDTH)

    # 3. The Steering Logic
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    # 4. The Propulsion Logic
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self):
        if self.timer > 0:
            return
        self.timer = PLAYER_SHOOT_COOLDOWN
        self.shoot_sound.play()  # The sound fires with the bullet
        # ... spawn logic ...

        # RESET: Lock the trigger for 0.3 seconds
        self.timer = PLAYER_SHOOT_COOLDOWN

        # ACTION: Create the shot
        new_shot = Shot(self.position.x, self.position.y)
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def update(self, dt):
        # 1. Bleed the timer pressure every frame
        self.timer -= dt
        keys = pygame.key.get_pressed()

        # 1. Capture Mouse State
        # returns a tuple: (left_click, middle_click, right_click)
        mouse_buttons = pygame.mouse.get_pressed()

        # 2. TRIGGER: Check if the Left Button (index 0) is pressed
        if mouse_buttons[0]:
            self.shoot()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        if self.position.x > SCREEN_WIDTH:
            self.position.x = 0
        elif self.position.x < 0:
            self.position.x = SCREEN_WIDTH

        # Vertical Wrap
        if self.position.y > SCREEN_HEIGHT:
            self.position.y = 0
        elif self.position.y < 0:
            self.position.y = SCREEN_HEIGHT
