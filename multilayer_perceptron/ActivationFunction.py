import math


class ActivationFunction:

    def activate(self, x):
        raise NotImplementedError

    def derivative(self, output=None, weighted_sum=None):
        raise NotImplementedError

    def name(self):
        raise NotImplementedError


class Sigmoid(ActivationFunction):
    def activate(self, x):
        return 1 / (1 + math.exp(-x))

    def derivative(self, output=None, weighted_sum=None):
        return output * (1 - output)

    def name(self):
        return("sigmoid")

class ReLU(ActivationFunction):
    def activate(self, x):
        return max(0, x)

    def derivative(self, output=None, weighted_sum=None):
        if(weighted_sum > 0):
            return 1
        else:
            return 0

    def name(self):
        return("relu")


class TanH(ActivationFunction):
    def activate(self, x):
        return (math.exp(x) - math.exp(-x)) / (math.exp(x) + math.exp(-x))

    def derivative(self, output=None, weighted_sum=None):
        return (1 - output ** 2)

    def name(self):
        return("tanh")


class LeakyReLU(ActivationFunction):
    alpha: float

    def __init__(self, alpha):
        self.alpha = alpha

    def activate(self, x):
        if x > 0:
            return x
        else:
            return x * self.alpha

    def derivative(self, output=None, weighted_sum=None):
        if(weighted_sum > 0):
            return 1
        else:
            return self.alpha

    def name(self):
        return 'leaky_relu'

ACTIVATION_FUNCTIONS = {
    "sigmoid": Sigmoid,
    "tanh": TanH,
    "relu": ReLU,
    "leaky_relu": LeakyReLU
}
