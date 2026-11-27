import pygame

RESOLUTION = (1254, 627)
START_POS = (140, 355)

def convert_map_border_to_mask(path):
    """Converts the border image to a pygame mask (0 or 1)"""
    return pygame.mask.from_surface(pygame.image.load(path))
    