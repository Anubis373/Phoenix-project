from Layer import Layer
from ActivationFunction import ActivationFunction


class Network:
    layers: list[Layer]

    def __init__(self, layer_sizes: list[int], activation_function: ActivationFunction):
        self.layers = []
        for i in range(1, len(layer_sizes)):
            self.layers.append(Layer(layer_sizes[i], layer_sizes[i-1], activation_function))

    @classmethod
    def init_from_list(cls, layer_list: list):
        network = cls.__new__(cls)
        network.layers = layer_list
        return network

    def compute(self, inputs: list):
        current = inputs
        for layer in self.layers:
            layer.compute(current)
            current = layer.outputs
        return current

    def calculate_delta(self, expected_outputs: list[float]):
        self.layers[-1].calculate_delta(expected_outputs)
        for i in range(len(self.layers) - 2, -1, -1):
            self.layers[i].calculate_delta(next_layer=self.layers[i+1])

    def update_weights(self, rate: float):
        for layer in self.layers:
            layer.update_weights(rate)
