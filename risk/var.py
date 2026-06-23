import numpy as np


class ValueAtRisk:

    def __init__(self, confidence_level=0.95):
        self.confidence_level = confidence_level

    def historical_var(self, returns):

        returns = np.array(returns)

        var = np.percentile(
            returns,
            (1 - self.confidence_level) * 100
        )

        return abs(var)

    def parametric_var(self, mean, std):

        z_score = {
            0.90: 1.28155,
            0.95: 1.64485,
            0.99: 2.32635
        }.get(self.confidence_level, 1.64485)

        return abs(mean - z_score * std)

    def monte_carlo_var(self, simulated_returns):

        return abs(
            np.percentile(
                simulated_returns,
                (1 - self.confidence_level) * 100
            )
        )