print("==================================================")
print("🛡️ AWS IAM SECURITY COMPLIANCE AUDITOR (OFFLINE)")
print("==================================================")

# Clean, verified data array of corporate IAM Users
iam_users_payload = [
    {"username": "suzan_admin", "group": "Admins", "mfa_enabled": True, "attached_policies": ["AdministratorAccess"]},
    {"username": "tanaka_dev", "group": "Developers", "mfa_enabled": True, "attached_policies": ["AmazonS3FullAccess", "AmazonEC2ReadOnly"]},
    {"username": "marketing_intern", "group": "Marketing", "mfa_enabled": False, "attached_policies": ["AdministratorAccess", "BillingFullAccess"]},
    {"username": "test_automation_service", "group": "Services", "mfa_enabled": False, "attached_policies": ["AmazonS3ReadOnly"]}
]

print("🔍 Auditing user accounts for security compliance breaches...\n")

breach_count = 0

for user in iam_users_payload:
    print(f"👤 Checking User: {user['username']} (Group: {user['group']})")
    
    # BREACH 1: Non-Admins having Administrator Access
    if user["group"] != "Admins" and "AdministratorAccess" in user["attached_policies"]:
        print("   🚨 SECURITY VIOLATION: Non-admin user possesses AdministratorAccess!")
        breach_count += 1
        
    # BREACH 2: Human users without Multi-Factor Authentication (MFA) enabled
    if user["group"] != "Services" and not user["mfa_enabled"]:
        print("   ❌ VULNERABILITY: Human account active without MFA enabled!")
        breach_count += 1
        
    print("   [Check Complete]\n")

print("==================================================")
print("📊 SECURITY AUDIT REPORT SUMMARY:")
print(f"🛑 Critical Security Breaches Found: {breach_count}")
if breach_count > 0:
    print("⚠️  STATUS: COMPLIANCE FAILED. Review alerts immediately.")
else:
    print("🟢 STATUS: SECURE. All users compliant.")
print("==================================================")
