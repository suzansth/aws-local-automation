print("==================================================")
print("⚙️  AWS EC2 IDLE RESOURCE CLEANER ACTIVATED (OFFLINE)")
print("==================================================")

# Simulated payload returning active EC2 instances and their average CPU utilization metrics
ec2_inventory = [
    {"instance_id": "i-abc12345", "family": "t3.micro", "cpu_utilization": 45.2, "status": "running"},
    {"instance_id": "i-xyz67890", "family": "c5.2xlarge", "cpu_utilization": 1.2, "status": "running"},
    {"instance_id": "i-mem11223", "family": "r5.xlarge", "cpu_utilization": 89.7, "status": "running"},
    {"instance_id": "i-tst44556", "family": "t3.small", "cpu_utilization": 0.0, "status": "running"},
]

print("🔍 Auditing EC2 inventory for idle, high-cost waste...\n")

servers_terminated = 0
total_money_saved_hourly = 0.0

for server in ec2_inventory:
    print(f"🖥️  Analyzing {server['instance_id']} [Family: {server['family']}, CPU: {server['cpu_utilization']}%]")
    
    # RULE: If a server has less than 5% CPU usage, it is considered IDLE.
    if server["cpu_utilization"] < 5.0:
        print(f"   ⚠️  CRITICAL IDLE ALERT: Server is wasting money!")
        
        # Calculate simulated savings based on instance family size
        if "xlarge" in server["family"] or "2xlarge" in server["family"]:
            savings = 0.34  # High cost waste
            print(f"   🛑 ACTION: Terminating expensive instance to stop billing.")
        else:
            savings = 0.02  # Low cost waste
            print(f"   ⚠️  ACTION: Stopping low-cost developer instance.")
            
        servers_terminated += 1
        total_money_saved_hourly += savings
    else:
        print("   🟢 Status: Active workload detected. Keeping operational.")
    print("   [Scan Complete]\n")

print("==================================================")
print("📊 CLEANUP EXECUTION REPORT:")
print(f"♻️  Idle Servers Processed/Cleaned: {servers_terminated}")
print(f"💵 Total Extrapolated Savings: ${total_money_saved_hourly:.2f} USD/hour")
print("==================================================")
