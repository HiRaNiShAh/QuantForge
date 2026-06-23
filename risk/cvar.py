import numpy as np


class ConditionalValueAtRisk:

    def __init__(self, confidence_level=0.95):
        self.confidence_level = confidence_level

    def calculate(self, returns):

        returns = np.array(returns)

        threshold = np.percentile(
            returns,
            (1 - self.confidence_level) * 100
        )

        tail_losses = returns[
            returns <= threshold
        ]

        return abs(
            tail_losses.mean()
        )