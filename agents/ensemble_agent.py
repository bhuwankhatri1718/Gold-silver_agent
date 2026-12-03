
def analyze_market(prices):
    """
    Analyze today's gold and silver prices against yesterday's prices.
    """

    analysis = {}

    for metal in ["gold", "silver"]:

        analysis[metal] = {}

        for unit in ["10_gram", "1_tola"]:

            today = prices[metal][unit]["today"]
            yesterday = prices[metal][unit]["yesterday"]

            difference = today - yesterday

            if yesterday != 0:
                percentage_change = (difference / yesterday) * 100
            else:
                percentage_change = 0

            if difference > 0:
                trend = "Increased"
            elif difference < 0:
                trend = "Decreased"
            else:
                trend = "Unchanged"

            analysis[metal][unit] = {
                "today": today,
                "yesterday": yesterday,
                "difference": difference,
                "percentage_change": round(percentage_change, 2),
                "trend": trend
            }

    return analysis


if __name__ == "__main__":

    sample_prices = {
        "gold": {
            "10_gram": {"today": 214080, "yesterday": 209450},
            "1_tola": {"today": 249700, "yesterday": 244300}
        },
        "silver": {
            "10_gram": {"today": 2876.5, "yesterday": 2718},
            "1_tola": {"today": 3355, "yesterday": 3170}
        }
    }

    result = analyze_market(sample_prices)

    print("\n--- MARKET ANALYSIS ---")

    for metal, units in result.items():
        print(f"\n{metal.upper()}")

        for unit, data in units.items():
            print(f"{unit}: {data}")
