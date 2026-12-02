import pygame


class Camera:
    position: pygame.Vector2
    zoom_factor: float
    screen: pygame.Surface

    def __init__(self):
        self.position = pygame.Vector2(0, 0)
        self.zoom_factor = 1

    def move(self, distance: pygame.Vector2):
        self.position -= distance / self.zoom_factor

    def world_to_camera(self, position: pygame.Vector2):
        return (position - self.position) * self.zoom_factor

    def camera_to_world(self, position: pygame.Vector2):
        return (position / self.zoom_factor) + self.position

    def zoom_to(self, factor: float,
                absolute_mouse_position: pygame.Vector2,
                relative_mouse_pos: pygame.Vector2):
        self.zoom_factor *= factor
        self.position = absolute_mouse_position - (relative_mouse_pos / self.zoom_factor)
