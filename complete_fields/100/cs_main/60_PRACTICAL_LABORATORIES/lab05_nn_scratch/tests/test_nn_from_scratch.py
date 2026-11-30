import sys
import os

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importing the module runs the full XOR training loop at module level.
import nn_from_scratch as nn


def test_sigmoid_bounds():
    assert 0.0 < nn.sigmoid(0.0) < 1.0
    assert nn.sigmoid(1000) <= 1.0
    assert nn.sigmoid(-1000) >= 0.0
    assert np.isclose(nn.sigmoid(0.0), 0.5)


def test_loss_positive_and_small_when_correct():
    y = np.array([[1.0], [0.0]])
    good = nn.loss(np.array([[0.99], [0.01]]), y)
    bad = nn.loss(np.array([[0.01], [0.99]]), y)
    assert good > 0 and bad > 0
    assert good < bad


def test_xor_learned_predictions():
    z1 = nn.X @ nn.W1 + nn.b1
    a1 = np.tanh(z1)
    yhat = nn.sigmoid(a1 @ nn.W2 + nn.b2)
    pred = (yhat > 0.5).astype(int).ravel()
    assert pred.tolist() == [0, 1, 1, 0]
    assert nn.loss(yhat, nn.Y) < 0.01
