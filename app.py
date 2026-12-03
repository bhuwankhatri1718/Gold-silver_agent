
import gradio as gr
import pandas as pd

from framework.agent_framework import run_agent
from agents.scanner_agent import fetch_market_prices
from agents.ensemble_agent import analyze_market


def get_market_data():
    prices = fetch_market_prices()
    analysis = analyze_market(prices)

    return prices, analysis


def create_dashboard():
    try:
        prices, analysis = get_market_data()

        gold = analysis["gold"]["1_tola"]
        silver = analysis["silver"]["1_tola"]

        updated_at = prices.get("updated_at", "Unavailable")

        return f"""
        <div class="market-grid">

            <div class="price-card gold-card">
                <div class="card-label">GOLD · 1 TOLA</div>
                <div class="price">NPR {gold['today']:,.2f}</div>
                <div class="change">
                    {gold['trend']} · {gold['percentage_change']:+.2f}%
                </div>
                <div class="previous">
                    Yesterday: NPR {gold['yesterday']:,.2f}
                </div>
            </div>

            <div class="price-card silver-card">
                <div class="card-label">SILVER · 1 TOLA</div>
                <div class="price">NPR {silver['today']:,.2f}</div>
                <div class="change">
                    {silver['trend']} · {silver['percentage_change']:+.2f}%
                </div>
                <div class="previous">
                    Yesterday: NPR {silver['yesterday']:,.2f}
                </div>
            </div>

        </div>

        <div class="updated">
            Last updated: {updated_at}
            <br>
            Source: FENEGOSIDA
        </div>
        """

    except Exception as e:
        return f"<div class='error'>Unable to load market data: {e}</div>"


def create_chart():
    try:
        prices, analysis = get_market_data()

        data = pd.DataFrame({
            "Metal": ["Gold", "Gold", "Silver", "Silver"],
            "Unit": ["10 Gram", "1 Tola", "10 Gram", "1 Tola"],
            "Today": [
                prices["gold"]["10_gram"]["today"],
                prices["gold"]["1_tola"]["today"],
                prices["silver"]["10_gram"]["today"],
                prices["silver"]["1_tola"]["today"]
            ],
            "Yesterday": [
                prices["gold"]["10_gram"]["yesterday"],
                prices["gold"]["1_tola"]["yesterday"],
                prices["silver"]["10_gram"]["yesterday"],
                prices["silver"]["1_tola"]["yesterday"]
            ]
        })

        data["Item"] = data["Metal"] + " - " + data["Unit"]

        chart_data = data.melt(
            id_vars=["Item"],
            value_vars=["Today", "Yesterday"],
            var_name="Date",
            value_name="Price (NPR)"
        )

        return chart_data

    except Exception:
        return pd.DataFrame(
            columns=["Item", "Date", "Price (NPR)"]
        )


def chat(user_message, history):
    if not user_message.strip():
        return "Please enter a question."

    try:
        return run_agent(user_message)
    except Exception as e:
        return f"An error occurred: {str(e)}"


custom_css = """
.gradio-container {
    max-width: 1200px !important;
    margin: auto !important;
}

.market-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    margin: 15px 0;
}

.price-card {
    padding: 25px;
    border-radius: 15px;
    background: var(--block-background-fill);
    border: 1px solid var(--border-color-primary);
}

.gold-card {
    border-top: 4px solid #D4A017;
}

.silver-card {
    border-top: 4px solid #8A9BA8;
}

.card-label {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    color: var(--body-text-color-subdued);
}

.price {
    font-size: 30px;
    font-weight: 750;
    margin: 14px 0;
}

.change {
    font-size: 15px;
    font-weight: 600;
    color: var(--body-text-color);
}

.previous {
    margin-top: 12px;
    font-size: 13px;
    color: var(--body-text-color-subdued);
}

.updated {
    font-size: 12px;
    color: var(--body-text-color-subdued);
    margin: 10px 0 20px;
}

.error {
    padding: 15px;
    border-radius: 10px;
    color: var(--body-text-color);
}

@media (max-width: 650px) {
    .market-grid {
        grid-template-columns: 1fr;
    }
}
"""


with gr.Blocks(
    theme=gr.themes.Soft(),
    css=custom_css,
    title="Nepal Market Research Agent"
) as demo:

    gr.Markdown(
        """
        # Nepal Gold & Silver Market Research Agent

        Monitor Nepal's official gold and silver reference prices
        and interact with your AI market research agents.
        """
    )

    with gr.Tab("Market Dashboard"):

        gr.Markdown("### Today's Market Overview")

        dashboard = gr.HTML(
            value=create_dashboard
        )

        refresh_button = gr.Button(
            "Refresh Market Data",
            variant="primary"
        )

        refresh_button.click(
            fn=create_dashboard,
            outputs=dashboard
        )

        gr.Markdown("### Gold & Silver Price Comparison")

        chart = gr.BarPlot(
    value=create_chart,
    x="Item",
    y="Price (NPR)",
    color="Date",
    title="Today's Price vs Yesterday's Price",
    height=400
)
        chart_refresh = gr.Button("Refresh Chart")

        chart_refresh.click(
            fn=create_chart,
            outputs=chart
        )

    with gr.Tab("AI Market Assistant"):

        gr.Markdown(
            """
            ### Ask the Market Research Agent

            Ask questions about gold and silver prices in Nepal.
            """
        )

        gr.ChatInterface(
            fn=chat,
            examples=[
                "What is today's gold price?",
                "What is today's silver price?",
                "Compare gold and silver prices today."
            ]
        )

    gr.Markdown(
        """
        ---
        **Data Source:** Federation of Nepal Gold & Silver Dealers' Association (FENEGOSIDA)

        *Prices are reference market rates and may differ from individual jewellery shop prices.*
        """
    )


if __name__ == "__main__":
    demo.launch()
