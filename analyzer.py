import pandas as pd

def analyze_expenses(expenses_json):
    df = pd.DataFrame(expenses_json)

    insights, savings, anomalies = [], [], []

    # Insights
    total = df["amount"].sum()
    food = df[df["category"]=="Food"]["amount"].sum()
    transport = df[df["category"]=="Transport"]["amount"].sum()
    insights.append(f"Total spent: ₨{total:,.0f}")
    insights.append(f"Food: ₨{food:,.0f} ({food/total*100:.1f}%)")
    insights.append(f"Transport: ₨{transport:,.0f} ({transport/total*100:.1f}%)")

    # Savings
    if food > 10000:
        savings.append("Cutting eating out could save ~₨3,000/month")
    if transport > 8000:
        savings.append("Using public transport could save ~₨2,000/month")

    # Anomalies
    high = df[df["amount"] > 20000]
    for _, row in high.iterrows():
        anomalies.append(f"Check large expense: {row['description']} ₨{row['amount']:,}")

    # Budget Plan
    budget = {
        "Food": int(total*0.25),
        "Transport": int(total*0.15),
        "Bills": int(total*0.20),
        "Shopping": int(total*0.10),
        "Savings": int(total*0.20),
        "Other": int(total*0.10)
    }

    markdown = "## Insights\n"
    for i in insights: markdown += f"- {i}\n"
    markdown += "\n## Savings\n"
    for s in savings: markdown += f"- {s}\n"
    markdown += "\n## Anomalies\n"
    for a in anomalies: markdown += f"- {a}\n"
    markdown += "\n## 30-day Budget\n"
    for k,v in budget.items(): markdown += f"- {k}: ₨{v:,}\n"

    return markdown
