import pygame
from .tracer import Tracer

NB_TRACERS = 5

class Car(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.tracers = [Tracer for _ in range(NB_TRACERS)]
    
    def move(): ...
    
    @property
    def tracer(self, tracer):
        """Get the tracers values so the agent can make a decision"""
        return self.tracers[tracer]
    
    @tracer.setter
    def traer(self, tracer, new_value):
        self.tracers[tracer] = new_value
        
    def update_tracers(self):
        # update each tracer
        [tracer.update() for tracer in self.tracers]