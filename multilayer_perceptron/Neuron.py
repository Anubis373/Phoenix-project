from ActivationFunction import *
import random


class Neuron:
    weighted_sum: float
    return_value: float
    weights: list[float]
    bias: float
    inputs: list[float]
    delta: float
    activation_function: ActivationFunction

    def __init__(self, size: int, activation_function: ActivationFunction):
        self.weighted_sum = 0
        self.weights = [random.uniform(-1, 1) for i in range(size)]
        self.return_value = 0
        self.bias = 1
        self.inputs = []
        self.delta = 0
        self.activation_function = activation_function

    @classmethod
    def init_from_dict(cls, neuron_dict: dict):
        neuron = cls.__new__(cls)
        neuron.weights = neuron_dict["weights"]
        neuron.bias = neuron_dict["bias"]
        neuron.activation_function = ACTIVATION_FUNCTIONS[neuron_dict["activation_function"]]
        neuron.inputs = []
        neuron.delta = 0
        neuron.weighted_sum = 0
        neuron.return_value = 0
        return neuron

    def linear_sum(self, inputs: list[float]):
        self.inputs = inputs
        self.weighted_sum = 0
        for i in range(len(inputs)):
            self.weighted_sum += self.weights[i] * inputs[i]
        self.weighted_sum += self.bias
        return(self.weighted_sum)

    def activate(self):
        self.return_value = self.activation_function.activate(x=self.weighted_sum)
        return self.return_value

    def process(self, inputs: list[float]):
        self.linear_sum(inputs=inputs)
        return self.activate()

    def calculate_delta(self, signal: float):
        self.delta = signal * self.activation_function.derivative(output=self.return_value,
                                                                  weighted_sum=self.weighted_sum)

    def update_weights(self, rate: float):
        for i in range(len(self.weights)):
            self.weights[i] += rate * self.delta * self.inputs[i]

    def update_bias(self, rate: float):
        self.bias += rate*self.delta
    