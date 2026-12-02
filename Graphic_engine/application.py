import pygame
from Graphic_engine.Core.context import Context
from renderer import Renderer
from Graphic_engine.Objects.camera import Camera
from Graphic_engine.Core.event_handler import Handler


class Application:
    context: Context
    renderer: Renderer
    camera: Camera
    running: bool
    event_handler: Handler

    def __init__(self, window_size: pygame.Vector2):
        self.camera = Camera()
        self.context = Context(self.camera)
        self.renderer = Renderer(window_size)
        self.event_handler = Handler(self.context)
        self.running = True

    def run(self):
        while self.running:
            self.update()
            self.render()

    def update(self):
        self.context.mouse.update_position(self.context.camera)
        self.running = self.event_handler.handle_events()

    def render(self):
        self.renderer.screen.fill("black")
        for layer in self.context.layers:
            self.renderer.render_layer(layer, self.context.camera)
            for neuron in layer.neurons:
                self.renderer.render_neuron(self.context.camera.world_to_camera(neuron.position),
                                            self.context.camera.zoom_factor,
                                            layer.neuron_radius)
        pygame.display.flip()
