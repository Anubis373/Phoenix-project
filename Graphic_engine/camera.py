import pygame
import neuron


class Camera:
    position: pygame.Vector2
    zoom_factor: float
    screen: pygame.Surface
    items: list
    mouse_pos: pygame.Vector2
    last_mouse_position: pygame.Vector2
    absolute_mouse_pos: pygame.Vector2
    dragging: bool

    def __init__(self, size: pygame.Vector2):
        self.position = pygame.Vector2(0, 0)
        self.zoom_factor = 1
        self.screen = pygame.display.set_mode(size, flags=0, display=0, vsync=0)
        self.items = []
        self.mouse_pos = pygame.Vector2(0, 0)
        self.last_mouse_position = pygame.Vector2(0, 0)
        self.absolute_mouse_pos = pygame.Vector2(0, 0)
        self.dragging = False

    def move(self, distance: pygame.Vector2):
        self.position -= distance / self.zoom_factor

    def add_item(self, item):
        self.items.append(item)

    def update(self):
        self.screen.fill("black")
        self.mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        self.absolute_mouse_pos = pygame.Vector2(self.mouse_pos / self.zoom_factor) + self.position

        for item in self.items:
            item.draw(self.screen, self.position, self.zoom_factor)
        pygame.display.flip()

    def zoom_to_mouse(self, factor: float):
        self.zoom_factor *= factor
        self.position = self.absolute_mouse_pos - (self.mouse_pos / self.zoom_factor)