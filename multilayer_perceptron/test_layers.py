from Layer import Layer
import math


def test_init():
    layer = Layer(2, 3)
    assert len(layer.neurons) == 2
    assert len(layer.neurons[0].weights) == 3
    assert layer.neurons[0].weights == [0, 0, 0]
    assert layer.neurons[0].bias == 1


def test_compute():
    inputs = [0, 2, 0.5]
    layer = Layer(2, 3)
    layer.neurons[0].weights = [0, 2, 0]
    layer.compute(inputs)
    assert math.isclose(layer.outputs[0], 0.9933071491)
    assert math.isclose(layer.outputs[1], 0.7310585786)


def test_calculate_delta_output():
    layer = Layer(2, 3)
    outputs = [0, 1, 2]
    for neuron in layer.neurons:
        neuron.return_value = 2
        neuron.delta = 0
    layer.calculate_delta_output(outputs)
    assert layer.neurons[0].delta == 4
    assert layer.neurons[1].delta == 2


def test_calculate_delta_hidden():
    hidden = Layer(1, 1)
    output = Layer(2, 1)
    hidden.neurons[0].return_value = 0.6
    output.neurons[0].delta = 0.2
    output.neurons[1].delta = 0.1
    output.neurons[0].weights[0] = 0.5
    output.neurons[1].weights[0] = 0.3
    hidden.calculate_delta_hidden(output)
    assert math.isclose(
        hidden.neurons[0].delta,
        0.0312,
        rel_tol=1e-9
    )