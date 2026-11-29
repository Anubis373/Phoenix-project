from Network import Network
from data import Data


class Learner:
    network: Network
    dataset: list[Data]
    learning_rate: float

    def __init__(self, learning_rate: float, training_data: list[Data], network: Network):
        self.learning_rate = learning_rate
        self.dataset = training_data
        self.network = network

    def calculate_delta(self, data):
        self.network.calculate_delta(data.output)

    def update_weights(self):
        self.network.update_weights(self.learning_rate)

    def learn(self, duration: int):
        for i in range(duration):
            for data in self.dataset:
                self.network.compute(data.inputs)
                self.calculate_delta(data)
                self.update_weights()
