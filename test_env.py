print("==================================================")
print("📦 LOCAL AWS AUTOMATION MONITOR ACTIVE (OFFLINE)")
print("==================================================")

# This simulates an AWS database payload holding server data
aws_simulated_data = [
    {"server_id": "i-091a2b3c4d", "type": "t2.micro", "status": "running", "cost_per_hour": 0.0116},
    {"server_id": "i-088f7e6d5c", "type": "m5.large", "status": "running", "cost_per_hour": 0.096},
    {"server_id": "i-077a1b2c3d", "type": "t2.micro", "status": "stopped", "cost_per_hour": 0.00},
    {"server_id": "i-055z9y8x7w", "type": "c5.xlarge", "status": "running", "cost_per_hour": 0.17},
]

print("🔍 Scanning simulated infrastructure...\n")

total_running_servers = 0
total_hourly_cost = 0.0

# Using Python logic to filter and clean the data
for server in aws_simulated_data:
    if server["status"] == "running":
        total_running_servers += 1
        total_hourly_cost += server["cost_per_hour"]
        print(f"⚠️ ALERT: High-Cost Server {server['server_id']} ({server['type']}) is RUNNING.")
            # Add this check to flag servers costing more than $0.05 per hour
        if server["cost_per_hour"] > 0.05:
            print(f"🔥 CRITICAL: {server['server_id']} is costing too much! Needs immediate review.")

print("\n==================================================")
print(f"📊 REPORT SUMMARY:")
print(f"🟢 Active Running Servers: {total_running_servers}")
print(f"💰 Total Cost Per Hour: ${total_hourly_cost:.4f} USD")
print("==================================================")
