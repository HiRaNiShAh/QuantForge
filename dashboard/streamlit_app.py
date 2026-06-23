import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from data.fetch_data import fetch_stock_data
from models.gbm import GeometricBrownianMotion
from models.jump_diffusion import JumpDiffusion
from models.heston import HestonModel

from risk.var import ValueAtRisk
from risk.cvar import ConditionalValueAtRisk


def run_dashboard():

    st.set_page_config(
        page_title="QuantForge",
        page_icon="📈",
        layout="wide"
    )

    st.title("📈 QuantForge")
    st.subheader(
        "Institutional Portfolio Risk & Monte Carlo Analytics"
    )

    st.sidebar.header("Simulation Settings")

    ticker = st.sidebar.text_input(
        "Ticker",
        value="AAPL"
    )

    model_type = st.sidebar.selectbox(
        "Simulation Model",
        [
            "GBM",
            "Jump Diffusion",
            "Heston"
        ]
    )

    simulations = st.sidebar.slider(
        "Simulations",
        1000,
        50000,
        10000,
        step=1000
    )

    days = st.sidebar.slider(
        "Forecast Horizon",
        30,
        504,
        252
    )

    try:

        prices = fetch_stock_data(ticker)

# Convert DataFrame -> Series if single ticker
        if isinstance(prices, pd.DataFrame):
          prices = prices.squeeze()

        latest_price = float(prices.iloc[-1])

        returns = prices.pct_change().dropna()

        mu = float(returns.mean() * 252)
        sigma = float(returns.std() * np.sqrt(252))
 
        st.metric(
            "Current Price",
            f"${latest_price:.2f}"
        )

        if model_type == "GBM":

            model = GeometricBrownianMotion(
                latest_price,
                mu,
                sigma,
                trading_days=days,
                simulations=simulations
            )

        elif model_type == "Jump Diffusion":

            model = JumpDiffusion(
                latest_price,
                mu,
                sigma,
                trading_days=days,
                simulations=simulations
            )

        else:

            model = HestonModel(
                latest_price,
                mu,
                trading_days=days,
                simulations=simulations
            )

        paths = model.simulate()

        st.subheader(
            "Monte Carlo Paths"
        )

        sample = pd.DataFrame(
            paths[:, :30]
        )

        st.line_chart(sample)

        final_prices = paths[-1]

        st.subheader(
            "Terminal Price Distribution"
        )

        hist_df = pd.DataFrame(
            {"Price": final_prices}
        )

        fig = px.histogram(
            hist_df,
            x="Price",
            nbins=50
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        var95 = ValueAtRisk(
            0.95
        ).historical_var(
            final_prices
            / latest_price
            - 1
        )

        cvar95 = ConditionalValueAtRisk(
            0.95
        ).calculate(
            final_prices
            / latest_price
            - 1
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "VaR 95%",
            f"-{var95:.2%}"
        )

        col2.metric(
            "CVaR 95%",
            f"-{cvar95:.2%}"
        )

    except Exception as e:

        st.error(
            str(e)
        )


if __name__ == "__main__":
    run_dashboard()