print("==================================================")
print("🌐 AWS VPC NETWORK SECURITY COMPLIANCE GUARD")
print("==================================================")

# Simulated return data of corporate network resources inside a VPC
vpc_subnets = [
    {"subnet_id": "subnet-0111a", "type": "public", "contains_data": "frontend_web_server"},
    {"subnet_id": "subnet-0222b", "type": "private", "contains_data": "secure_payment_gateway"},
    {"subnet_id": "subnet-0333c", "type": "public", "contains_data": "customer_database_secrets"},
    {"subnet_id": "subnet-0444d", "type": "private", "contains_data": "backend_app_api"},
]

for subnet in vpc_subnets:

    if subnet["type"] == "public" and "database_secrets" in subnet["contains_data"]:
        print(f"🚨 EXPOSURE CRITICAL: [contain_data] is sitting on a PUBLIC subnet [subnet_id]!")