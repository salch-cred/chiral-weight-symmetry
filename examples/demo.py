from src.model import ChiralLayer
import numpy as np
l = ChiralLayer()
print('Chiral forward:', l.forward(np.array([1, 2, 3])))