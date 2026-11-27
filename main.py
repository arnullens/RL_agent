import pygame
from src.functions import RESOLUTION, START_POS, convert_map_border_to_mask
from src.tracer import Tracer
from src.car import Car

pygame.init()

display = pygame.display.set_mode(RESOLUTION)
background = pygame.transform.scale(pygame.image.load("assets/test_map.png"), RESOLUTION)
borders = convert_map_border_to_mask("assets/test_map_border.png")
car = Car(START_POS, "assets/car.png", borders)

tracers = [Tracer(START_POS, i, 150, borders) for i in range(-160, 0, 20)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    car.render(background)
    car.update(1/60)
    
    
    
    display.blit(background, (0, 0))
    display.blit(car, START_POS)
    pygame.display.flip()