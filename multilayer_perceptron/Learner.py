from Network import Network
from data import Data
class Learner:
    network: Network
    dataset: list[Data]
    learning_rate: int

    def __init__(self, learning_rate: int, training_data: list[Data], network: Network):
        self.learning_rate = learning_rate
        self.dataset = training_data
        self.network = network

    def get_error(self, expected: list[float], result: list[float]):
        error = 0
        for i in range(len(expected)):
            output_error = expected[i] - result[i]
            output_error *= output_error
            error += output_error
        error *= 1/2
        return(error)