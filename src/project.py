import pygame
import random

def main():
    pygame.init()

    width = 600
    height = 1000
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Cosmo")

    background_color = (25, 25, 45)

    clock = pygame.time.Clock()
    fps = 60

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(background_color)
        pygame.display.flip()

    pygame.quit()




if __name__ == "__main__":
    main()