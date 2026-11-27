import pygame
from math import radians, sin, cos
from bresenham import bresenham
from .functions import RESOLUTION

class Tracer:
    """A tracer is a ray used for wall detection. It is the input of the RL model."""
    def __init__(self, start, angle, length, wall_mask):
        self.start = start
        self.angle = radians(angle)
        self.length = length
        self.end = self._end()
        self.mask = wall_mask
    
    def measure(self):
        """Return the length of the tracer"""
        return self.end - self.start
    
    def render(self, surface):
        """Renders the tracer """
        pygame.draw.line(surface, 'red', self.start, self.end)
    
    def check_collision(self):
        """Check the collision of the tracer with the wall mask, and return it's first point of collision"""
        # trace a line
        line = list(bresenham(*self.start, *self.end))
        # intersection with the mask
        collision_point = self._intersection(line, self.mask)
        if collision_point is not None:
            # return collision point
            return collision_point
        return None
    
    def update(self, car_position):
        self.start = car_position
        collision_point = self.check_collision()
        if collision_point:
            # the intersection becomes the end
            self.end = collision_point
        else:
            self.end = self._end()

    def _end(self):
        return self.start[0] + int(cos(self.angle)*self.length), self.start[1] + int(sin(self.angle)*self.length)
        
    def _intersection(self, line, mask):
        """Return the first intersection between the tracer (`line`) and the mask (`mask`)"""
        # loop through the line points
        for point in line:
            # if the point is in the mask, return
            if mask.get_at(point):
                return point
        return None
        