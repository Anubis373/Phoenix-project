import pygame
from Graphic_engine.Objects.layer_visual import LayerVisual
from Graphic_engine.Objects.camera import Camera


class Renderer:
    screen: pygame.Surface

    def __init__(self, size: pygame.Vector2):
        self.screen = pygame.display.set_mode(size, flags=0, display=0, vsync=0)

    def render_neuron(self, neuron_position: pygame.Vector2, zoom_factor: float, neuron_radius: int):
        pygame.draw.circle(self.screen, (255, 255, 255), neuron_position, neuron_radius * zoom_factor, 0)

    def render_layer(self, layer: LayerVisual, camera: Camera):
        world_rect = layer.get_rect()
        screen_pos = camera.world_to_camera(world_rect.topleft)
        screen_rect = pygame.Rect(
            screen_pos.x,
            screen_pos.y,
            world_rect.width * camera.zoom_factor,
            world_rect.height * camera.zoom_factor
        )
        pygame.draw.rect(self.screen, (255, 0, 0), screen_rect, 2)
