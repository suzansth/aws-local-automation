import json

print("==================================================")
print("📂 AWS EXTERNAL JSON BILLING PARSER (LOCAL)")
print("==================================================")

# This command opens and loads your separate JSON data file automatically
with open("aws_billing.json", "r") as file:
    billing_data = json.load(file)

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
tokyo_total_cost = 0.0

for item in billing_data:
    if item["region"] == "ap-northeast-1":
        tokyo_total_cost += item["cost_usd"]
print(f"💰 Total AWS Bill for Tokyo Region: ${tokyo_total_cost}")