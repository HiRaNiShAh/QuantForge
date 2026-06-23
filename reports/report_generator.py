from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


class ReportGenerator:

    def __init__(
        self,
        filename="quantforge_report.pdf"
    ):

        self.filename = filename

    def generate(
        self,
        ticker,
        current_price,
        var95,
        cvar95
    ):

        doc = SimpleDocTemplate(
            self.filename
        )

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph(
                "QuantForge Report",
                styles["Title"]
            )
        )

        content.append(
            Spacer(1, 20)
        )

        content.append(
            Paragraph(
                f"Ticker: {ticker}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"Current Price: ${current_price:.2f}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"VaR (95%): {var95:.2%}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"CVaR (95%): {cvar95:.2%}",
                styles["Normal"]
            )
        )

        doc.build(content)

        return self.filename