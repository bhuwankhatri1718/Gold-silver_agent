
import requests


def fetch_market_prices():
    """
    Fetch the latest gold and silver prices from FENEGOSIDA.
    """

    url = "https://api.fenegosida.org/api/website/v1/Dashboard/today"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    records = response.json()

    market_data = {
        "gold": {},
        "silver": {},
        "updated_at": records[0]["todayDate"] if records else None
    }

    for record in records:
        rate_type = record["rateType"]

        if "सुन" in rate_type:
            metal = "gold"
        elif "चाँदी" in rate_type:
            metal = "silver"
        else:
            continue

        if "१० ग्राम" in rate_type:
            unit = "10_gram"
        elif "१ तोला" in rate_type:
            unit = "1_tola"
        else:
            continue

        market_data[metal][unit] = {
            "today": record["todayBaseRatePerGram"],
            "yesterday": record["yestardayBaseRatePerGram"]
        }

    return market_data


if __name__ == "__main__":

    prices = fetch_market_prices()

    print("\n--- NEPAL GOLD AND SILVER MARKET PRICES ---")

    print("\nGOLD")
    print("10 Gram:", prices["gold"]["10_gram"])
    print("1 Tola:", prices["gold"]["1_tola"])

    print("\nSILVER")
    print("10 Gram:", prices["silver"]["10_gram"])
    print("1 Tola:", prices["silver"]["1_tola"])

    print("\nLast Updated:", prices["updated_at"])
