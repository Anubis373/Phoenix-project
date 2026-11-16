import pygame
from neuron import Neuron
from camera import Camera
from event_handler import Handler


# initialization of pygame
pygame.init()
# Initialize the camera object
screen_size = pygame.Vector2(1280, 720)
camera = Camera(screen_size)
# Initialize the clock
clock = pygame.time.Clock()
# Initialize the event handler
handler = Handler(camera)

# Initialize example neurons
item_position = pygame.Vector2(10, 10)
item_position2 = pygame.Vector2(100, 100)
neuron = Neuron(item_position)
neuron2 = Neuron(item_position2)
camera.add_item(neuron)
camera.add_item(neuron2)


running = True
dt = 0

# Main loop
while(running):
    camera.update()
    running = handler.handle_events()
    # Sets fps to 60
    clock.tick(60)
pygame.quit()
