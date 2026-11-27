import pygame
from src.functions import RESOLUTION, START_POS, convert_map_border_to_mask
from src.tracer import Tracer

pygame.init()

display = pygame.display.set_mode(RESOLUTION)
background = pygame.transform.scale(pygame.image.load("assets/test_map.png"), RESOLUTION)
car = pygame.transform.scale_by(pygame.image.load("assets/car.png"), 0.4)
borders = convert_map_border_to_mask("assets/test_map_border.png")

# BEGIN TEST
tracers = [Tracer(START_POS, i, 150, borders) for i in range(-160, 0, 20)]
# END TEST

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    # BEGIN TEST
    for tracer in tracers:
        tracer.update(START_POS)
        tracer.render(background)
    # END TEST
    
    display.blit(background, (0, 0))
    display.blit(car, START_POS)
    pygame.display.flip()