from __future__ import annotations
from Neuron import Neuron
from ActivationFunction import ActivationFunction


class Layer:
    neurons: list[Neuron]
    outputs: list[float]

    def __init__(self, neuron_count: int, input_size: int, activation_function: ActivationFunction):
        self.neurons = []
        for i in range(neuron_count):
            self.neurons.append(Neuron(input_size, activation_function))
        self.outputs = []

    @classmethod
    def init_from_list(cls, neurons: list):
        layer = cls.__new__(cls)
        layer.neurons = neurons
        layer.outputs = []
        return layer

    def compute(self, inputs):
        self.outputs = []
        for neuron in self.neurons:
            self.outputs.append(neuron.process(inputs))

    def calculate_delta_output(self, expecteds: list[float]):
        for i in range(len(self.neurons)):
            error = expecteds[i] - self.neurons[i].return_value
            self.neurons[i].calculate_delta(error)

    def calculate_delta_hidden(self, next_layer: Layer):
        for neuron_index, neuron in enumerate(self.neurons):
            signal = 0
            for next_neuron in next_layer.neurons:
                signal += next_neuron.weights[neuron_index] * next_neuron.delta
            neuron.calculate_delta(signal)

    def calculate_delta(self, expecteds=None, next_layer=None):
        if expecteds is not None:
            self.calculate_delta_output(expecteds)
        elif next_layer is not None:
            self.calculate_delta_hidden(next_layer)
        else:
            raise ValueError("Missing value")

    def update_weights(self, rate: float):
        for neuron in self.neurons:
            neuron.update_weights(rate)
            neuron.update_bias(rate)
