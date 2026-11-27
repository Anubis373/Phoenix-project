import math


def sigmoid(x: float):
    return 1 / (1+math.exp(-x))


def sigmoid_derivative(output: float):
    dj = output * (1 - output)
    return dj
