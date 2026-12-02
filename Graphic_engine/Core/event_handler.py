import pygame
from Graphic_engine.Core.context import Context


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
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.context.mouse.dragging = True
                    self.context.mouse.last_relative_position = pygame.Vector2(event.pos)
                if event.button == 4:
                    self.context.camera.zoom_to(1.1,
                                                self.context.mouse.absolute_position,
                                                self.context.mouse.relative_position)
                if event.button == 5:
                    self.context.camera.zoom_to(1 / 1.1,
                                                self.context.mouse.absolute_position,
                                                self.context.mouse.relative_position)
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.context.mouse.dragging = False
            if event.type == pygame.MOUSEMOTION:
                if (self.context.mouse.dragging):
                    current = pygame.Vector2(event.pos)
                    delta = current - self.context.mouse.last_relative_position
                    self.context.camera.move(delta)
                    self.context.mouse.last_relative_position = current
        self.handle_keys()
        return True

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        if(keys[pygame.K_RIGHT]):
            self.context.camera.move(pygame.Vector2(-1, 0))
        if(keys[pygame.K_LEFT]):
            self.context.camera.move(pygame.Vector2(1, 0))
        if(keys[pygame.K_UP]):
            self.context.camera.move(pygame.Vector2(0, 1))
        if(keys[pygame.K_DOWN]):
            self.context.camera.move(pygame.Vector2(0, -1))
