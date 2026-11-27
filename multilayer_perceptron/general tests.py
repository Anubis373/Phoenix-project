from Network import Network
from data import Data
from Learner import Learner

network = Network([2, 5, 5, 1])
data = [Data([0, 0], [0]),
        Data([0, 1], [1]),
        Data([1, 0], [1]),
        Data([1, 1], [0])]
learner = Learner(0.1, data, network)

learner.learn(10000)

print(network.compute([0, 0]))
print(network.compute([0, 1]))
print(network.compute([1, 0]))
print(network.compute([1, 1]))