import numpy as np


class HestonModel:

    def __init__(
        self,
        initial_price,
        mu,
        v0=0.04,
        kappa=2.0,
        theta=0.04,
        xi=0.3,
        rho=-0.7,
        trading_days=252,
        simulations=5000
    ):

        self.initial_price = initial_price
        self.mu = mu
        self.v0 = v0
        self.kappa = kappa
        self.theta = theta
        self.xi = xi
        self.rho = rho
        self.trading_days = trading_days
        self.simulations = simulations

    def simulate(self):

        dt = 1 / self.trading_days

        prices = np.zeros(
            (self.trading_days + 1,
             self.simulations)
        )

        variance = np.zeros_like(prices)

        prices[0] = self.initial_price
        variance[0] = self.v0

        for t in range(1, self.trading_days + 1):

            z1 = np.random.normal(
                size=self.simulations
            )

            z2 = (
                self.rho * z1
                + np.sqrt(1 - self.rho**2)
                * np.random.normal(
                    size=self.simulations
                )
            )

            variance[t] = np.maximum(
                variance[t - 1]
                + self.kappa
                * (
                    self.theta
                    - variance[t - 1]
                )
                * dt
                + self.xi
                * np.sqrt(
                    variance[t - 1]
                )
                * np.sqrt(dt)
                * z2,
                0
            )

            prices[t] = (
                prices[t - 1]
                * np.exp(
                    (
                        self.mu
                        - 0.5
                        * variance[t - 1]
                    )
                    * dt
                    + np.sqrt(
                        variance[t - 1]
                    )
                    * np.sqrt(dt)
                    * z1
                )
            )

        return prices