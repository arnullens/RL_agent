import pygame
from .functions import RESOLUTION, convert_map_border_to_mask
from .tracer import Tracer

pygame.init()

START_POS = (83, 255)

display = pygame.display.set_mode(RESOLUTION)
background_image = pygame.transform.scale(pygame.image.load("assets/test_map.png"), RESOLUTION)
car = pygame.transform.scale_by(pygame.image.load("assets/car.png"), 0.4)
borders = convert_map_border_to_mask("assets/test_map_border.png")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    
    
    display.blit(background_image, (0, 0))
    display.blit(car, START_POS)
    pygame.display.flip()