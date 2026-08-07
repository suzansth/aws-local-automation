print("==================================================")
print("💰 AWS BUDGET & COST THRESHOLD MONITOR (LOCAL)")
print("==================================================")

# Simulated return data from the AWS Budgets service engine
department_budgets = [
    {"dept": "Engineering_R_and_D", "limit_usd": 5000, "forecasted_spend_usd": 5800},
    {"dept": "Marketing_Publicity", "limit_usd": 2000, "forecasted_spend_usd": 1500},
    {"dept": "Data_Analytics_Core", "limit_usd": 10000, "forecasted_spend_usd": 10200},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for budget in department_budgets:
    if budget["forecasted_spend_usd"] > budget["limit_usd"]:
        print(f"🔥 BUDGET ALERT: {budget['dept']} is forecasted to breach limit! Target: ${budget['forecasted_spend_usd']} / Limit: ${budget['limit_usd']}") 