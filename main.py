import sys
import pygame
import random
from logger import log_state, log_event
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Audio Reservoir
    pygame.mixer.music.load("assets/theme_song.wav")
    pygame.mixer.music.set_volume(0.8)
    pygame.mixer.music.play(-1)

    death_snd = pygame.mixer.Sound("assets/death.wav")
    shoot_snd = pygame.mixer.Sound("assets/laser.wav")
    explosion_snd = pygame.mixer.Sound("assets/explosion.wav")
    shoot_snd.set_volume(0.3)

    # Group Manifolds
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable  # Removed redundant ()
    Shot.containers = (shots, updatable, drawable)

    # Instantiate
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, shoot_snd)
    AsteroidField()  # We don't need "field =" (Clears the 'unused' warning)

    score = 0
    font = pygame.font.SysFont("Arial", 36, bold=True)

    stars = []
    for _ in range(150):  # Using _ is a pro-move for "unused loop variable"
        stars.append((
            random.randint(0, SCREEN_WIDTH),
            random.randint(0, SCREEN_HEIGHT),
            random.randint(100, 255)
        ))

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for obj in updatable:
            obj.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                pygame.mixer.music.stop()
                death_snd.play()
                pygame.time.delay(2000)
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    explosion_snd.play()
                    asteroid.split()
                    shot.kill()
                    score += 100

        screen.fill("black")

        for star in stars:
            s_color = (star[2], star[2], star[2])
            pygame.draw.circle(screen, s_color, (star[0], star[1]), 1)

        for obj in drawable:
            obj.draw(screen)

        # HUD Layer
        score_surf = font.render(f"SCORE: {score}", True, (255, 255, 255))
        screen.blit(score_surf, (20, 20))

        bday_surf = font.render("HAPPY BIRTHDAY JOHNNY!", True, PLAYER_COLOR)
        screen.blit(bday_surf, (SCREEN_WIDTH - bday_surf.get_width() - 20, 20))

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()





