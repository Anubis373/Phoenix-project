import pygame


class Mouse:
    absolute_position: pygame.Vector2
    relative_position: pygame.Vector2
    last_relative_position: pygame.Vector2
    dragging: bool

    def __init__(self):
        self.absolute_position = pygame.Vector2(0, 0)
        self.relative_position = pygame.Vector2(0, 0)
        self.last_relative_position = pygame.Vector2(0, 0)
        self.dragging = False
