import pygame
from Graphic_engine.Objects.camera import Camera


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

    def update_position(self, camera: Camera):
        self.last_relative_position = self.relative_position
        self.relative_position = pygame.Vector2(pygame.mouse.get_pos())
        self.absolute_position = camera.camera_to_world(self.relative_position)
