class Model:
    neurons = []

    def __init__(self, neurons):
        neurons = neurons
    
    def propagate(self, inputs):
        
        for neuron in neurons:
            input_value = 0
            for input_neuron in neuron.input_connections:
                input_value += input_neuron.activate()



class Neuron:
    output_connections  = []
    input_connections   = []
    
    def __init__(self, neuron_id, bias, output_connections, input_connections):
        neuron_id = neuron_id
        input_connections = input_connections
        output_connections = output_connections
        bias = bias

    def activate(self, x):
        # ReLU for now
        # TODO: Add other activation functions
        return x if x > 0 else 0

