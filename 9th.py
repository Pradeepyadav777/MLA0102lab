# feedforward_nn.py
import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

class NeuralNetwork:
    def __init__(self):
        self.w1 = [[20, 20], [-20, -20]]
        self.b1 = [-10, 30]
        self.w2 = [[20, 20]]
        self.b2 = [-30]

    def forward(self, x):
        h = [sigmoid(sum(xi * wi for xi, wi in zip(x, w)) + b) for w, b in zip(self.w1, self.b1)]
        o = [sigmoid(sum(hi * wi for hi, wi in zip(h, w)) + b) for w, b in zip(self.w2, self.b2)]
        return o[0]

if __name__ == "__main__":
    nn = NeuralNetwork()
    print("XOR Demo:")
    for x in [(0,0),(0,1),(1,0),(1,1)]:
        print(f"{x} -> {round(nn.forward(x), 3)}")
