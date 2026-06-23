import yfinance as yf
import pandas as pd


def fetch_stock_data(tickers, start="2020-01-01"):
    """
    Fetch adjusted close prices from Yahoo Finance.
    """

    data = yf.download(
        tickers,
        start=start,
        auto_adjust=True,
        progress=False
    )

    if "Close" in data:
        return data["Close"]

    return data


def calculate_returns(price_data):
    """
    Daily percentage returns.
    """
    return price_data.pct_change().dropna()


def annualized_statistics(returns):
    """
    Annualized mean return and covariance.
    """

    mean_returns = returns.mean() * 252
    covariance = returns.cov() * 252

    return mean_returns, covariance