print("==================================================")
print("🤝 AWS SHARED RESPONSIBILITY AUDITOR (OFFLINE)")
print("==================================================")

# Simulated checklist tracking security duties and if they have been completed
security_checklist = [
    {"task": "Patching physical hypervisor software", "owned_by": "AWS", "status": "completed"},
    {"task": "Upgrading guest OS security patches on EC2", "owned_by": "Customer", "status": "pending"},
    {"task": "Physical destruction of broken hard drives", "owned_by": "AWS", "status": "completed"},
    {"task": "Enabling Multi-Factor Authentication on root", "owned_by": "Customer", "status": "pending"},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for item in security_checklist:
    if item["owned_by"] == "Customer" and item["status"] == "pending":
        print(f"❌ CUSTOMER BREACH: Team must complete task: {item['task']} immediately!")