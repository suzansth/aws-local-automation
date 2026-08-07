print("==================================================")
print("🛡️  AWS CONFIG & CLOUDTRAIL COMPLIANCE SCANNER")
print("==================================================")

# Simulated combined data payload representing resource modifications and user tracking
audit_logs = [
    {"resource": "sg-secure-prod", "changed_by": "suzan_admin", "is_approved_vendor": True, "action": "Port 80 Allowed"},
    {"resource": "s3-finance-backup", "changed_by": "external_contractor_dev", "is_approved_vendor": False, "action": "Public Read Enabled"},
    {"resource": "ec2-payment-api", "changed_by": "system_auto_scale", "is_approved_vendor": True, "action": "Instance Terminated"},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for log in audit_logs:
    if log["is_approved_vendor"] == False:
        print(f"🚨 COMPLIANCE BREACH: Unapproved user {log['changed_by']} executed '{log['action']}' on {log['resource']}!")