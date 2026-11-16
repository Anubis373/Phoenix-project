import pygame


class Neuron:
    position: pygame.Vector2

    def __init__(self, position: pygame.Vector2):
        self.position = position

    def draw(self, window: pygame.Surface, camera_position: pygame.Vector2, zoom_factor: float):
        relative_position = self.calculate_relative_position(camera_position, zoom_factor)
        pygame.draw.circle(window, (255, 255, 255), relative_position, 30 * zoom_factor)

    def move(self, distance: pygame.Vector2):
        self.position.x += distance.x
        self.position.y += distance.y

    def calculate_relative_position(self, camera_position: pygame.Vector2, zoom_factor: float):
        relative_x = self.position.x - camera_position.x
        relative_y = self.position.y - camera_position.y
        relative_position = pygame.Vector2(relative_x, relative_y)
        relative_position *= zoom_factor
        return relative_position
