print("==================================================")
print("🚀 AWS AUTOMATED DEPLOYMENT METHOD ROUTER")
print("==================================================")

# Simulated internal deployment ticket request records
ticket_requests = [
    {"team": "Frontend_Web_Devs", "needs_custom_vpc": False, "upload_type": "raw_code"},
    {"team": "DevOps_Infrastructure_Core", "needs_custom_vpc": True, "upload_type": "json_blueprint"},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for ticket in ticket_requests:

    if ticket["upload_type"] == "raw_code":
        service = "AWS Beanstalk (PaaS)"

    elif ticket["upload_type"] == "json_blueprint":
        service = "AWS CloudFormation (IaC)"

    print(f"🛠️  TEAM: {ticket['team']} should deploy using {service}.")
    