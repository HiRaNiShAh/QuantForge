import numpy as np


class GeometricBrownianMotion:

    def __init__(
        self,
        initial_price,
        mu,
        sigma,
        trading_days=252,
        simulations=10000
    ):
        self.initial_price = initial_price
        self.mu = mu
        self.sigma = sigma
        self.trading_days = trading_days
        self.simulations = simulations

    def simulate(self):

        dt = 1 / self.trading_days

        paths = np.zeros(
            (self.trading_days + 1, self.simulations)
        )

        paths[0] = self.initial_price

        random_numbers = np.random.standard_normal(
            (self.trading_days, self.simulations)
        )

        for t in range(1, self.trading_days + 1):

            paths[t] = (
                paths[t - 1]
                * np.exp(
                    (self.mu - 0.5 * self.sigma**2) * dt
                    + self.sigma * np.sqrt(dt)
                    * random_numbers[t - 1]
                )
            )

        return paths