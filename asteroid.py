import pygame,random
from circleshape import *
from constants import *

# Base class for game objects
class Asteroid(CircleShape):
    def __init__(self, x, y,radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        return pygame.draw.circle(surface=screen,color = "white",center =self.position,radius=self.radius ,width=2)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(20,50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        v1 = self.velocity.copy().rotate(angle)*1.2
        v2 = self.velocity.copy().rotate(-angle)*1.2

        aster1 = Asteroid(self.position.x,self.position.y,new_radius)
        aster1.velocity = v1
        aster2 = Asteroid(self.position.x,self.position.y,new_radius)
        aster2.velocity = v2