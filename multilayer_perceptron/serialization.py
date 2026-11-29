import json
from Neuron import Neuron
from Layer import Layer
from Network import Network
from ActivationFunction import *


def dump_neuron(neuron: Neuron):
    dictionnary = {}
    dictionnary["weights"] = neuron.weights
    dictionnary["activation_function"] = neuron.activation_function.name()
    dictionnary["bias"] = neuron.bias
    return dictionnary


def dump_layer(layer: Layer):
    layer_dict = {}
    layer_dict["neurons"] = []
    for i, neuron in enumerate(layer.neurons):
        layer_dict["neurons"].append(dump_neuron(neuron))
    return layer_dict


def dump_network(network: Network):
    network_dict = {}
    network_dict["version"] = "1.0.0"
    network_dict["layers"] = []
    for layer in network.layers:
        network_dict["layers"].append(dump_layer(layer))
    with open("model.json", "w") as file:
        json.dump(network_dict, file, indent=4)


def load_neuron(neuron_dict: dict):
    size = len(neuron_dict["weights"])
    activation_function = ACTIVATION_FUNCTIONS[neuron_dict["activation_function"]]
    neuron = Neuron(size, activation_function)
    neuron.weights = neuron_dict["weights"]
    neuron.bias = neuron_dict["bias"]
    print(neuron.weights)





network = Network([1, 3, 3, 1], TanH())
dump_network(network)
