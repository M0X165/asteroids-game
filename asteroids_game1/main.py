import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
      pygame.init()
      screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

      print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
      print(f"Screen width: {SCREEN_WIDTH}")
      print(f"Screen height: {SCREEN_HEIGHT}")

      clock = pygame.time.Clock()
      dt = 0

      asteroids = pygame.sprite.Group()
      updatable = pygame.sprite.Group()
      drawable = pygame.sprite.Group()
      shots = pygame.sprite.Group()
      Asteroid.containers = (asteroids, updatable, drawable)
      Shot.containers = (shots, updatable, drawable)
      Player.containers = (updatable, drawable )
      AsteroidField.containers = (updatable )


      player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
      asteroid_field = AsteroidField()

      while True:
          log_state()
          screen.fill("black")
          dt = clock.tick(60) / 1000

          for dra in  drawable:
            dra.draw(screen)

          for upd in  updatable:
            upd.update(dt)

          for ast in asteroids:
              if player.collides_with(ast):
                  log_event("player_hit")
                  print("Game over!")
                  sys.exit()

          for shot in shots:
              for ast in asteroids:
                if shot.collides_with(ast):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()

          pygame.display.flip()

          for event in pygame.event.get():
              if event.type == pygame.QUIT:
                  return

if __name__ == "__main__":
    main()
