import pandas as pd


class StressTester:

    @staticmethod
    def market_crash(
        portfolio_value,
        crash_percent=0.30
    ):

        return portfolio_value * (
            1 - crash_percent
        )

    @staticmethod
    def interest_rate_shock(
        portfolio_value,
        shock_percent=0.10
    ):

        return portfolio_value * (
            1 - shock_percent
        )

    @staticmethod
    def custom_scenario(
        portfolio_value,
        loss_percent
    ):

        return portfolio_value * (
            1 - loss_percent
        )

    @staticmethod
    def scenario_table(
        portfolio_value
    ):

        scenarios = {
            "2008 Crash": 0.50,
            "COVID Crash": 0.35,
            "Rate Shock": 0.15,
            "Mild Correction": 0.10
        }

        results = []

        for name, shock in scenarios.items():

            results.append({
                "Scenario": name,
                "Portfolio Value":
                portfolio_value * (1 - shock)
            })

        return pd.DataFrame(results)