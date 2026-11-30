import json
from Neuron import Neuron
from Layer import Layer
from Network import Network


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
    neuron = Neuron.init_from_dict(neuron_dict)
    return neuron


def load_layer(layer_dict: dict):
    neuron_list = []
    for neuron in layer_dict["neurons"]:
        neuron_list.append(load_neuron(neuron))
    layer = Layer.init_from_list(neuron_list)
    return layer


def load_network_dict(network_dict: dict):
    layer_list = []
    for layer in network_dict["layers"]:
        layer_list.append(load_layer(layer))
    network = Network.init_from_list(layer_list)
    return network


def load_network(path: str):
    with open(path, "r") as file:
        network_dict = json.load(file)
    network = load_network(network_dict)
    return network
