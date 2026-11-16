import pygame
from camera import Camera


class Handler:
    camera: Camera

    def __init__(self, camera: Camera):
        self.camera = camera

    def handle_events(self):
        # Allows for event.get
        pygame.event.pump()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            # Mouse event handling
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.camera.dragging = True
                    self.camera.last_mouse_position = pygame.Vector2(event.pos)
                if event.button == 4:
                    self.camera.zoom_to_mouse(1.1)
                if event.button == 5:
                    self.camera.zoom_to_mouse(1/1.1)
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.camera.dragging = False
            if event.type == pygame.MOUSEMOTION:
                if (self.camera.dragging):
                    current = pygame.Vector2(event.pos)
                    delta = current - self.camera.last_mouse_position
                    self.camera.move(delta)
                    self.camera.last_mouse_position = current

        self.handle_keys()
        return True

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        if(keys[pygame.K_RIGHT]):
            self.camera.move(pygame.Vector2(-5, 0))
        if(keys[pygame.K_LEFT]):
            self.camera.move(pygame.Vector2(5, 0))
        if(keys[pygame.K_UP]):
            self.camera.move(pygame.Vector2(0, 5))
        if(keys[pygame.K_DOWN]):
            self.camera.move(pygame.Vector2(0, -5))
