import numpy as np
class ChiralLayer:
    def __init__(self):
        self.w_left = np.random.randn(3, 3)
        self.w_right = np.random.randn(3, 3)
    def forward(self, x):
        return np.dot(self.w_left, x) + np.dot(self.w_right, -x)