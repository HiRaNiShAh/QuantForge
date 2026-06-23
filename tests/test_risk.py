from risk.var import ValueAtRisk
from risk.cvar import ConditionalValueAtRisk


def test_var():

    sample_returns = [
        -0.05,
        -0.02,
        0.01,
        0.03
    ]

    var = ValueAtRisk(
        confidence_level=0.95
    )

    assert (
        var.historical_var(
            sample_returns
        ) > 0
    )


def test_cvar():

    sample_returns = [
        -0.05,
        -0.02,
        0.01,
        0.03
    ]

    cvar = ConditionalValueAtRisk(
        confidence_level=0.95
    )

    assert (
        cvar.calculate(
            sample_returns
        ) > 0
    )