import sys
import pygame
from logger import log_state, log_event
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    # 1. Start the Factory Pumps
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # 2. Set up the Manifold System (Groups)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # 3. Link Classes to Containers (The Wiring)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # 4. Instantiate the Fixtures
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    # 5. The Main Loop (The pH Cycle)
    while True:
        log_state()

        # Check for user input (The Filter Check)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Step 1: Update the game world
        for obj in updatable:
            obj.update(dt)

        # --- Inside the while True loop, after updatable.update(dt) ---

        # 1. Check Player vs Asteroids (The "Game Over" sensor)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            # 2. Check Asteroid vs Shots (The "Search and Destroy" manifold)
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    # The .kill() valve removes the object from ALL manifolds (groups)
                    asteroid.split()
                    shot.kill()


        # Inside your main loop after updating
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    # Replace asteroid.kill() with split()
                    asteroid.split()
                    shot.kill()

        # Step 2: Collision Detection (The Impact Sensor)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Step 3: Draw the Game (The Clear Water Phase)
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # Step 4: Regulate the Flow (FPS Control)
        ms_passed = clock.tick(60)
        dt = ms_passed / 1000


if __name__ == "__main__":
    main()



