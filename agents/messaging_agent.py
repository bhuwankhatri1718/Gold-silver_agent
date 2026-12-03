
from datetime import datetime


def generate_market_report(result):
    """
    Convert market analysis into a readable report.
    """

    if "error" in result:
        return result["error"]

    prices = result["prices"]
    analysis = result["analysis"]

    report = []

    report.append("NEPAL GOLD AND SILVER MARKET REPORT")
    report.append("=" * 40)

    updated_at = prices.get("updated_at")

    if updated_at:
        updated_time = datetime.fromisoformat(
            updated_at
        ).strftime("%Y-%m-%d %H:%M UTC")

        report.append(f"Last Updated: {updated_time}")

    for metal, units in analysis.items():

        report.append(f"\n{metal.upper()}")
        report.append("-" * 30)

        for unit, data in units.items():

            unit_name = unit.replace("_", " ").title()

            report.append(f"\n{unit_name}")
            report.append(f"Today's Price: NPR {data['today']:,.2f}")
            report.append(f"Yesterday's Price: NPR {data['yesterday']:,.2f}")

            change = data["difference"]

            report.append(
                f"Change: {'+' if change > 0 else ''}NPR {change:,.2f}"
            )

            report.append(
                f"Percentage Change: {data['percentage_change']}%"
            )

            report.append(f"Trend: {data['trend']}")

    return "\n".join(report)


if __name__ == "__main__":

    sample_result = {
        "prices": {
            "updated_at": "2026-12-03T04:54:04.438+00:00"
        },
        "analysis": {
            "gold": {
                "1_tola": {
                    "today": 249700,
                    "yesterday": 244300,
                    "difference": 5400,
                    "percentage_change": 2.21,
                    "trend": "Increased"
                }
            }
        }
    }

    print(generate_market_report(sample_result))
