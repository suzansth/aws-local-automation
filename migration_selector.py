print("==================================================")
print("🚛 AWS SNOW FAMILY MIGRATION DEVICE SELECTOR")
print("==================================================")

# Simulated client migration pipeline data
migration_projects = [
    {"client": "Tokyo_Local_Clinic", "data_size_tb": 5},
    {"client": "Global_Bank_DataCenter", "data_size_tb": 85000},
    {"client": "Media_Production_Studio", "data_size_tb": 75},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for project in migration_projects:

    size = project["data_size_tb"]

    if size <= 10:
        device = " AWS Snowcone"

    elif size > 10 and size <= 100:
        device = "AWS Snowball Edge"
        
    else:
        device = "AWS Snowmobile"

    print(print(f"📦 CLIENT: {project['client']} requires {device} for migration."))