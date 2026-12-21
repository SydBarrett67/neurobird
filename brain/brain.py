class Model:
    neurons = []
    connections = []

    def __init__(self, neurons):
        neurons = neurons
    
    def propagate(self, inputs):

        
                



class Neuron:
    bias = 0

    def activate(self, x):
        # ReLU for now
        # TODO: Add other activation functions
        return x if x > 0 else 0

