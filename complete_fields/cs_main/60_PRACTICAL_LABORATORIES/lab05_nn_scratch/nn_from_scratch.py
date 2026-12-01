"""Lab 5: neural network from scratch (numpy only).

2-layer MLP (tanh hidden, sigmoid output) trained with full-batch gradient
descent on the XOR problem. Demonstrates forward/backward pass, loss, and
manual gradients — no ML framework.
"""

import numpy as np

rng = np.random.default_rng(0)

# XOR dataset
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
Y = np.array([[0], [1], [1], [0]], dtype=float)

# Architecture: 2 -> 8 (tanh) -> 1 (sigmoid)
W1 = rng.normal(0, 1, (2, 8)); b1 = np.zeros((1, 8))
W2 = rng.normal(0, 1, (8, 1)); b2 = np.zeros((1, 1))
LR = 0.5
EPOCHS = 30000


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def loss(yhat, y):
    eps = 1e-12
    return -np.mean(y * np.log(yhat + eps) + (1 - y) * np.log(1 - yhat + eps))


for epoch in range(EPOCHS):
    # forward
    z1 = X @ W1 + b1
    a1 = np.tanh(z1)
    z2 = a1 @ W2 + b2
    yhat = sigmoid(z2)
    L = loss(yhat, Y)

    # backward (binary cross-entropy + sigmoid => dz2 = (yhat - y)/n)
    n = X.shape[0]
    dz2 = (yhat - Y) / n
    dW2 = a1.T @ dz2
    db2 = dz2.sum(axis=0, keepdims=True)
    da1 = dz2 @ W2.T
    dz1 = da1 * (1 - a1 ** 2)          # tanh'
    dW1 = X.T @ dz1
    db1 = dz1.sum(axis=0, keepdims=True)

    W1 -= LR * dW1; b1 -= LR * db1
    W2 -= LR * dW2; b2 -= LR * db2

    if epoch % 10000 == 0:
        print(f"epoch {epoch:5d} loss {L:.6f}")

pred = (sigmoid(np.tanh(X @ W1 + b1) @ W2 + b2) > 0.5).astype(int).ravel()
print("predictions:", pred.tolist(), "targets:", Y.ravel().astype(int).tolist())
assert pred.tolist() == [0, 1, 1, 0]
print(f"Final loss {loss(sigmoid(np.tanh(X @ W1 + b1) @ W2 + b2), Y):.6f} — XOR learned.")
