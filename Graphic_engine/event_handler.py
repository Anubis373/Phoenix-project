import pygame
from context import Context


class Handler:
    context: Context

    def __init__(self, context: Context):
        self.context = context

    def handle_events(self):
        # Allows for event.get
        pygame.event.pump()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        self.handle_keys()
        return True

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        if(keys[pygame.K_RIGHT]):
            self.context.camera.move(pygame.Vector2(1, 0))
        if(keys[pygame.K_LEFT]):
            self.context.camera.move(pygame.Vector2(-1, 0))
        if(keys[pygame.K_UP]):
            self.context.camera.move(pygame.Vector2(0, -1))
        if(keys[pygame.K_DOWN]):
            self.context.camera.move(pygame.Vector2(0, 1))
