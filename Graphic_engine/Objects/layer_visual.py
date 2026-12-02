import pygame
from Graphic_engine.Objects.neuron_visual import NeuronVisual


class LayerVisual:
    position: pygame.Vector2
    neurons: list[NeuronVisual]
    neuron_spacing: int
    neuron_radius: int
    padding: int

    def __init__(self, position: pygame.Vector2,
                 neuron_spacing: int,
                 neuron_radius: int,
                 padding: int):
        self.position = position
        self.neurons = []
        self.neuron_spacing = neuron_spacing
        self.neuron_radius = neuron_radius
        self.padding = padding

    def move(self, distance: pygame.Vector2):
        self.position += distance
        self.update_layout()

    def get_rect(self):
        return pygame.Rect(
            self.position.x,
            self.position.y,
            (self.neuron_radius + self.padding) * 2,
            (len(self.neurons) * self.neuron_radius * 2
             + (len(self.neurons) - 1) * self.neuron_spacing
             + 2 * self.padding)
        )

    def add_neuron(self, neuron: NeuronVisual):
        self.neurons.append(neuron)
        self.update_layout()

    def update_layout(self):
        x = self.position.x + self.padding + self.neuron_radius
        for i, neuron in enumerate(self.neurons):
            y = (
                self.position.y
                + self.padding
                + self.neuron_radius
                + i * (
                        2 * self.neuron_radius
                        + self.neuron_spacing
                )
            )
            neuron.position = pygame.Vector2(x, y)
