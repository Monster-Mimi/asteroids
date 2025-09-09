import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable , drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid1 = pygame.sprite.Group()
    Asteroid.containers = (asteroid1, updatable,drawable)
    AsteroidField.containers = (updatable)
    asteroidfield = AsteroidField()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for shot in shots:
            for asteroid in asteroid1:
                if shot.hit(asteroid):
                    shot.kill()
                    asteroid.split()
        for asteroid in asteroid1:
            if player.hit(asteroid) == True:
                print("Game over!")
                sys.exit()
        updatable.update(dt)
        screen.fill("black")
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        ms = clock.tick(60)
        dt = ms / 1000
if __name__ == "__main__":
    main()
