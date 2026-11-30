import pygame
from context import Context
from renderer import Renderer
from camera import Camera
from event_handler import Handler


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
        self.running = self.event_handler.handle_events()

    def render(self):
        self.renderer.screen.fill("black")
        for neuron in self.context.neurons:
            neuron_position = self.context.camera.world_to_camera(neuron.position)
            self.renderer.render_neuron(neuron_position)
        pygame.display.flip()
