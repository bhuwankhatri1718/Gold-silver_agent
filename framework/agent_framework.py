
from agents.planning_agent import create_plan
from agents.scanner_agent import fetch_market_prices
from agents.ensemble_agent import analyze_market


def run_agent(user_query):

    # Step 1: Planning
    plan = create_plan(user_query)

    print("\n--- EXECUTION PLAN ---")
    print(plan)

    # Step 2: Scanning
    if plan["task"] == "fetch_market_prices":

        prices = fetch_market_prices()

        # Step 3: Analysis
        analysis = analyze_market(prices)

        return {
            "prices": prices,
            "analysis": analysis
        }

    return {
        "error": "Sorry, I could not understand your request."
    }


if __name__ == "__main__":

    result = run_agent("What is the gold and silver price today?")

    print("\n--- MARKET RESULTS ---")

    if "error" not in result:

        for metal, units in result["analysis"].items():

            print(f"\n{metal.upper()}")

            for unit, data in units.items():

                print(f"\n{unit}")
                print("Today's Price:", data["today"])
                print("Yesterday's Price:", data["yesterday"])
                print("Change:", data["difference"])
                print("Percentage:", data["percentage_change"], "%")
                print("Trend:", data["trend"])

    else:
        print(result["error"])
