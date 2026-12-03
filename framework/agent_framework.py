
from agents.planning_agent import create_plan
from agents.scanner_agent import fetch_market_prices
from agents.ensemble_agent import analyze_market
from agents.messaging_agent import generate_market_report


def run_agent(user_query):
    """
    Coordinate all agents and generate the final market report.
    """

    # 1. Planning Agent
    plan = create_plan(user_query)

    print("\n--- EXECUTION PLAN ---")
    print(plan)

    if plan["task"] != "fetch_market_prices":
        return "Sorry, I could not understand your request."

    # 2. Scanner Agent
    prices = fetch_market_prices()

    # 3. Ensemble Agent
    analysis = analyze_market(prices)

    # 4. Messaging Agent
    result = {
        "prices": prices,
        "analysis": analysis
    }

    report = generate_market_report(result)

    return report


if __name__ == "__main__":

    query = input("Ask about Nepal's gold and silver prices: ")

    final_report = run_agent(query)

    print("\n" + final_report)
