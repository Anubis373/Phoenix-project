import pygame
from application import Application
from Graphic_engine.Objects.neuron_visual import NeuronVisual
from Graphic_engine.Objects.layer_visual import LayerVisual

# initialization of pygame
pygame.init()

# Initialize the application object
window_size = pygame.Vector2(1280, 720)
app = Application(window_size)

layer = LayerVisual(pygame.Vector2(200, 200), neuron_spacing=15, neuron_radius=20, padding=3)
layer.add_neuron(NeuronVisual(pygame.Vector2(10, 10)))
layer.add_neuron(NeuronVisual(pygame.Vector2(10, 10)))
layer.add_neuron(NeuronVisual(pygame.Vector2(10, 10)))

app.context.add_layer(layer)

app.run()

pygame.quit()
