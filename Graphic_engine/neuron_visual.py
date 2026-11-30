import pygame


class NeuronVisual:
    position: pygame.Vector2

    def __init__(self, position: pygame.Vector2):
        self.position = position

    def move(self, distance: pygame.Vector2):
        self.position.x += distance.x
        self.position.y += distance.y
