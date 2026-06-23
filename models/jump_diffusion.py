import numpy as np


class JumpDiffusion:

    def __init__(
        self,
        initial_price,
        mu,
        sigma,
        jump_intensity=0.1,
        jump_mean=-0.02,
        jump_std=0.05,
        trading_days=252,
        simulations=10000
    ):

        self.initial_price = initial_price
        self.mu = mu
        self.sigma = sigma
        self.jump_intensity = jump_intensity
        self.jump_mean = jump_mean
        self.jump_std = jump_std
        self.trading_days = trading_days
        self.simulations = simulations

    def simulate(self):

        dt = 1 / self.trading_days

        paths = np.zeros(
            (self.trading_days + 1,
             self.simulations)
        )

        paths[0] = self.initial_price

        for t in range(1, self.trading_days + 1):

            z = np.random.normal(
                0,
                1,
                self.simulations
            )

            jumps = np.random.poisson(
                self.jump_intensity * dt,
                self.simulations
            )

            jump_sizes = np.random.normal(
                self.jump_mean,
                self.jump_std,
                self.simulations
            )

            paths[t] = (
                paths[t - 1]
                * np.exp(
                    (self.mu - 0.5 * self.sigma**2)
                    * dt
                    + self.sigma
                    * np.sqrt(dt)
                    * z
                    + jumps * jump_sizes
                )
            )

        return paths