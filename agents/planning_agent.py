
def create_plan(user_query):
    """
    Understand the user's question and decide which agent to use.
    """

    query = user_query.lower()

    if any(word in query for word in ["gold", "silver", "price", "rate"]):
        return {
            "task": "fetch_market_prices",
            "description": "Fetch the latest gold and silver market prices."
        }

    return {
        "task": "unknown",
        "description": "I could not understand the requested task."
    }


if __name__ == "__main__":
    plan = create_plan("What is the gold price today?")
    print(plan)
