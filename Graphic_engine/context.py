from mouse import Mouse
from camera import Camera
from neuron_visual import NeuronVisual


class Context:
    neurons: list[NeuronVisual]
    mouse: Mouse
    camera: Camera

    def __init__(self, camera: Camera):
        self.neurons = []
        self.mouse = Mouse()
        self.camera = camera

    def add_neuron(self, item):
        self.neurons.append(item)

    def remove_neuron(self, item):
        self.neurons.remove(item)
