import math
from Neuron import Neuron


def test_linear_sum():
    neuron = Neuron(3)
    neuron.weights[1] = 0.5
    neuron.weights[2] = 0.3
    inputs = [1, 0.2, 0.6]
    assert neuron.linear_sum(inputs) == 1.28
    assert neuron.weighted_sum == 1.28

def test_activate():
    neuron = Neuron(3)
    neuron.weights[1] = 0.5
    neuron.weights[2] = 0.3
    inputs = [1, 0.2, 0.6]
    neuron.linear_sum(inputs)
    assert math.isclose(neuron.activate(), 0.7824497764231124)
    assert math.isclose(neuron.return_value, 0.7824497764231124)

def test_calculate_delta():
    neuron = Neuron(3)
    neuron.return_value = 2
    neuron.calculate_delta(1)
    assert neuron.delta == -2

def test_update_weights():
    neuron = Neuron(3)
    neuron.delta = 1
    neuron.inputs = [1,2,3]
    neuron.update_weights(2)
    assert neuron.weights[0] == 2
    assert neuron.weights[1] == 4
    assert neuron.weights[2] == 6
