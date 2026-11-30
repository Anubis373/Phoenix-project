import pygame


class Renderer:
    screen: pygame.Surface

    def __init__(self, size: pygame.Vector2):
        self.screen = pygame.display.set_mode(size, flags=0, display=0, vsync=0)

    def render_circles(self):
        pygame.draw.circle(self.screen, (255, 255, 255), pygame.Vector2(100, 100), 100, 0)


    def render_neuron(self, neuron_position: pygame.Vector2):
        pygame.draw.circle(self.screen, (255, 255, 255), neuron_position, 100, 0)
