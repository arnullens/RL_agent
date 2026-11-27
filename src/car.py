import pygame
from .tracer import Tracer
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_a, K_z, K_d

# tracers
NB_TRACERS = 5
TRACER_LENGTH = 150
MIN_ANGLE = -160
MAX_ANGLE = 0
STEP_ANGLE = 20

# physics
ROTATION_ANGLE = 5

# image
IMAGE_SCALE = 0.4

class Car(pygame.sprite.Sprite):
    def __init__(self, position, image, wall_mask):
        # sprite
        super().__init__()
        self.image = pygame.transform.scale_by(pygame.image.load(image), IMAGE_SCALE)
        self.rect = self.image.get_rect()
        self.rect.center = position
        self.mask = pygame.mask.from_surface(self.image)
        self.frontcenter = (self.rect.x + self.rect.width // 2, self.rect.y)
        
        # physics
        self.speed = 10
        
        # tracers
        self.wall_mask = wall_mask
        self.tracers = [Tracer(self.rect.center, i, TRACER_LENGTH, self.wall_mask) for i in range(MIN_ANGLE, MAX_ANGLE, STEP_ANGLE)]
    
    def move_forward(self, dt):
        self.rect.x += self.speed * dt
    
    def turn_left(self, dt):
        pygame.transform.rotate(self.image, ROTATION_ANGLE*dt)
    
    def turn_right(self, dt):
        pygame.transform.rotate(self.image, -ROTATION_ANGLE*dt)
        
    def render(self, surface):
        # tracers
        for tracer in self.tracers:
                tracer.update(self.frontcenter)
                tracer.render(surface)
        # car
        surface.blit(self.image, self.rect)
        
    def update(self, dt):
        # update each tracer
        [tracer.update(self.frontcenter) for tracer in self.tracers]
        # check for death
        if self.mask.overlap(self.wall_mask, overlap): #! TODO : fix overlap
            raise Exception("Death.")
        # move
        keys = pygame.key.get_pressed()
        if keys[K_UP] or keys[K_z]: # forward + right/left is ok
            self.move_forward(dt)
        if keys[K_LEFT] or keys[K_d]:
            self.move_right(dt)
        elif keys[K_RIGHT] or keys[K_a]: # left OR right
            self.move_left(dt)
        
            
        