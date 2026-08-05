import csv

print("==================================================")
print("📊 AUTOMATED CSV STORAGE REPORT GENERATOR")
print("==================================================")

# Simulated data returning live S3 storage buckets and their sizing metrics
s3_bucket_inventory = [
    {"bucket_name": "production-user-photos", "size_gb": 450, "encrypted": True},
    {"bucket_name": "developer-temp-logs", "size_gb": 89, "encrypted": False},
    {"bucket_name": "marketing-video-archive", "size_gb": 2300, "encrypted": True},
    {"bucket_name": "finance-invoice-backup", "size_gb": 12, "encrypted": True},
]

# This command opens/creates a brand new CSV spreadsheet file safely
with open("s3_storage_report.csv", "w", newline="") as csv_file:
    # Setting up the writer tool and creating the top column header row
    writer = csv.writer(csv_file)
    writer.writerow(["Bucket Name", "Size (GB)", "Encryption Status", "Cost Tier"])

        # --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
    for bucket in s3_bucket_inventory:
        if bucket["size_gb"] > 500:
            tier = "High Cost"
        else:
            tier = "Standard Cost"
        
        # Fix 1 & 2: Removed print wrapper and aligned it to run for ALL buckets
        writer.writerow([bucket["bucket_name"], bucket["size_gb"], bucket["encrypted"], tier])

print("==================================================")
print("✅ SUCCESS: 's3_storage_report.csv' has been created!")
print("==================================================")
