from Network import Network
import math


def test_init():
    network = Network([1, 3, 3, 1])
    assert len(network.layers) == 3

    assert len(network.layers[0].neurons) == 3
    assert len(network.layers[1].neurons) == 3
    assert len(network.layers[2].neurons) == 1

    assert len(network.layers[0].neurons[0].weights) == 1

def test_network_delta_propagation():
    network = Network([1, 3, 3, 1])
    network.compute([1])
    network.calculate_delta([1])
    assert network.layers[2].neurons[0].delta != 0
    for neuron in network.layers[1].neurons:
        assert neuron.delta != 0
    for neuron in network.layers[0].neurons:
        assert neuron.delta != 0
