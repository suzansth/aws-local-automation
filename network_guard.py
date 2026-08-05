print("==================================================")
print("🔒 AWS NETWORK FIREWALL AUDITOR (OFFLINE)")
print("==================================================")

# Simulated return data from AWS Security Group rules
firewall_rules = [
    {"rule_id": "sg-rule-1", "port": 80, "protocol": "TCP", "source_cidr": "0.0.0.0/0", "status": "safe"},
    {"rule_id": "sg-rule-2", "port": 22, "protocol": "TCP", "source_cidr": "0.0.0.0/0", "status": "dangerous"},
    {"rule_id": "sg-rule-3", "port": 443, "protocol": "TCP", "source_cidr": "192.168.1.5/32", "status": "safe"},
    {"rule_id": "sg-rule-4", "port": 3389, "protocol": "TCP", "source_cidr": "0.0.0.0/0", "status": "dangerous"},
]
# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---

for rule in firewall_rules:
    # Checking if the source is public AND the port is a dangerous administrative port
    if rule["source_cidr"] == "0.0.0.0/0" and (rule["port"] == 22 or rule["port"] == 3389):
        # Fix: Wrapped the text string in print(f"...")
        print(f"🚨 FIREWALL BREACH: Port {rule['port']} is open to the public on {rule['rule_id']}!")
