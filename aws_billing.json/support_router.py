print("==================================================")
print("📞 AWS SUPPORT PLAN ESCALATION ROUTER")
print("==================================================")

# Simulated corporate profiles tracking active support tiers and live system issues
company_profiles = [
    {"company": "Startup_A", "support_plan": "Developer", "issue_severity": "critical_down"},
    {"company": "Enterprise_Bank", "support_plan": "Enterprise", "issue_severity": "critical_down"},
    {"company": "Ecom_Shop", "support_plan": "Business", "issue_severity": "production_impaired"},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---

for profile in company_profiles:
    # Fix 1: Changed 'item()' to 'profile[]' with square brackets
    if profile["support_plan"] == "Enterprise" and profile["issue_severity"] == "critical_down":
        # Fix 2: Added the 'f' prefix at the start of the print statement
        print(f"🔥 ESCALATION ACTIVE: Contact Dedicated TAM for {profile['company']} immediately! 15-min response window active.")
