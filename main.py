import pygame
from constants import *
from player import *
from circleshape import *

def main():
    pygame.get_init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    gamer = Player(x = SCREEN_WIDTH / 2,y = SCREEN_HEIGHT / 2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        gamer.draw(screen)
        gamer.update(dt)
        pygame.display.flip()
        clock.tick(60)
        dt = clock.tick(60) / 1000
        
if __name__ == "__main__":
    main()
