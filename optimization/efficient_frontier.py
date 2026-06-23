from pypfopt import EfficientFrontier
from pypfopt import risk_models
from pypfopt import expected_returns


class PortfolioOptimizer:

    def __init__(self, price_data):

        self.price_data = price_data

        self.mu = expected_returns.mean_historical_return(
            price_data
        )

        self.S = risk_models.sample_cov(
            price_data
        )

    def max_sharpe(self):

        ef = EfficientFrontier(
            self.mu,
            self.S
        )

        ef.max_sharpe()

        return ef.clean_weights()

    def min_volatility(self):

        ef = EfficientFrontier(
            self.mu,
            self.S
        )

        ef.min_volatility()

        return ef.clean_weights()

    def performance(self):

        ef = EfficientFrontier(
            self.mu,
            self.S
        )

        ef.max_sharpe()

        return ef.portfolio_performance(
            verbose=False
        )