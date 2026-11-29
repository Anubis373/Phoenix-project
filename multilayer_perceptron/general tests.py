from Network import Network
from data import Data
from Learner import Learner
from ActivationFunction import *

network = Network([3, 8, 8, 2], LeakyReLU(alpha=0.01))

for neuron in network.layers[-1].neurons:
    neuron.activation_function = Sigmoid()


data = [Data([0, 0, 0], [0, 0]),
        Data([0, 0, 1], [0, 1]),
        Data([0, 1, 0], [0, 1]),
        Data([0, 1, 1], [1, 0]),
        Data([1, 0, 0], [0, 1]),
        Data([1, 0, 1], [1, 0]),
        Data([1, 1, 0], [1, 0]),
        Data([1, 1, 1], [1, 1])]
learner = Learner(learning_rate=0.1,
                  training_data=data,
                  network=network)

learner.learn(50000)

print(network.compute([0, 0, 0]))
print(network.compute([0, 0, 1]))
print(network.compute([0, 1, 0]))
print(network.compute([0, 1, 1]))
print(network.compute([1, 0, 0]))
print(network.compute([1, 0, 1]))
print(network.compute([1, 1, 0]))
print(network.compute([1, 1, 1]))
