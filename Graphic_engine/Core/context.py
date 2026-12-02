from Graphic_engine.Core.mouse import Mouse
from Graphic_engine.Objects.camera import Camera
from Graphic_engine.Objects.layer_visual import LayerVisual


class Context:
    layers: list[LayerVisual]
    mouse: Mouse
    camera: Camera

    def __init__(self, camera: Camera):
        self.neurons = []
        self.mouse = Mouse()
        self.camera = camera
        self.layers = []

    def add_layer(self, layer):
        self.layers.append(layer)

    def remove_layer(self, layer):
        self.layers.remove(layer)
