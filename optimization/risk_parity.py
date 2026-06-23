import numpy as np
from scipy.optimize import minimize


class RiskParityPortfolio:

    def __init__(self, covariance_matrix):

        self.covariance_matrix = covariance_matrix

    def portfolio_risk(
        self,
        weights
    ):

        return np.sqrt(
            weights.T
            @ self.covariance_matrix
            @ weights
        )

    def risk_contribution(
        self,
        weights
    ):

        total_risk = self.portfolio_risk(
            weights
        )

        marginal = (
            self.covariance_matrix
            @ weights
        ) / total_risk

        return (
            weights
            * marginal
        )

    def optimize(self):

        n = len(
            self.covariance_matrix
        )

        initial_weights = (
            np.ones(n) / n
        )

        constraints = (
            {
                "type": "eq",
                "fun": lambda x:
                np.sum(x) - 1
            },
        )

        bounds = tuple(
            (0, 1)
            for _ in range(n)
        )

        def objective(weights):

            rc = self.risk_contribution(
                weights
            )

            target = np.mean(rc)

            return np.sum(
                (rc - target) ** 2
            )

        result = minimize(
            objective,
            initial_weights,
            bounds=bounds,
            constraints=constraints
        )

        return result.