import pygame
from application import Application
from neuron_visual import NeuronVisual

# initialization of pygame
pygame.init()

# Initialize the application object
window_size = pygame.Vector2(1280, 720)
app = Application(window_size)

app.context.add_neuron(NeuronVisual(pygame.Vector2(200, 200)))

app.run()

pygame.quit()
