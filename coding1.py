import math
import numpy as np

# Q1
P = [0.4, 0.6]   # black, white
Hx = 0

for pi in P:
    Hx -= pi * math.log2(pi)

print(Hx)

# Q2
PWW = 0.8   # white 2 white
PBW = 0.2   # white 2 black
PWB = 0.3   # black 2 white
PBB = 0.7   # black 2 black
Hx = 0

A = np.array([[PWW - 1, PWB],
              [1, 1]])
Y = np.array([[0], [1]])

X = np.linalg.solve(A, Y)   # PW, PB

PW, PB = X.flatten()
# print(PW, PB)

P = [PW, PW, PB, PB]
P_hat = [PWW, PBW, PWB, PBB]

for i, pi in enumerate(P):
    Hx -= pi * P_hat[i] * math.log2(P_hat[i])

print(Hx)
