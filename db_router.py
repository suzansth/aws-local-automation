print("==================================================")
print("🗄️  AWS RDS DATABASE TRAFFIC ROUTER (LOCAL)")
print("==================================================")

# Simulated active database monitoring payload
db_status_payload = [
    {"db_identifier": "rds-prod-sql", "primary_status": "failed", "traffic_type": "write", "multi_az": True},
    {"db_identifier": "rds-ecommerce-main", "primary_status": "healthy", "traffic_type": "read", "multi_az": True},
    {"db_identifier": "rds-analytics-reporting", "primary_status": "healthy", "traffic_type": "write", "multi_az": False},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---

for db in db_status_payload:
    # Condition 1: Check for failure and trigger Multi-AZ recovery
    if db["primary_status"] == "failed" and db["multi_az"] == True:
        print(f"🚨 FAILOVER TRIGGERED: Primary crashed! Migrating {db['db_identifier']} to standby AZ automatically.")
        
    # Condition 2: Use elif at the same indentation level to check a separate rule
    elif db["primary_status"] == "healthy" and db["traffic_type"] == "read":
        print(f"🔄 PERFORMANCE OPTIMIZATION: Routing read request to an RDS Read Replica for {db['db_identifier']}.")
