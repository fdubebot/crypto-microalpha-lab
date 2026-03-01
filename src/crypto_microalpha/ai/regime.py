from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Iterable


@dataclass
class OnlineLogisticRegimeModel:
    learning_rate: float = 0.2
    l2: float = 1e-4
    weights: list[float] = field(default_factory=lambda: [0.0, 0.0, 0.0, 0.0])
    bias: float = 0.0

    def _sigmoid(self, z: float) -> float:
        if z >= 0:
            ez = math.exp(-z)
            return 1.0 / (1.0 + ez)
        ez = math.exp(z)
        return ez / (1.0 + ez)

    def predict_proba(self, x: Iterable[float]) -> float:
        xv = list(x)
        z = self.bias + sum(w * v for w, v in zip(self.weights, xv))
        return self._sigmoid(z)

    def update(self, x: Iterable[float], y: int) -> float:
        xv = list(x)
        p = self.predict_proba(xv)
        err = p - float(y)
        for i in range(len(self.weights)):
            grad = err * xv[i] + self.l2 * self.weights[i]
            self.weights[i] -= self.learning_rate * grad
        self.bias -= self.learning_rate * err
        return p
