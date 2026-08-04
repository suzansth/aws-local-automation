print("==================================================")
print("📦 AWS S3 ARCHIVE AND LIFECYCLE SIMULATOR")
print("==================================================")

# A simulated list of corporate data archives
company_files = [
    {"name": "2025_legal_contracts.pdf", "retrieval_urgency": "12_hours", "type": "legal"},
    {"name": "breaking_news_broll.mp4", "retrieval_urgency": "minutes", "type": "media"},
    {"name": "active_website_logo.png", "retrieval_urgency": "immediate", "type": "active"},
]

print("⚙️ Evaluating ideal S3 Storage Classes based on metrics...\n")

for file in company_files:
    if file["retrieval_urgency"] == "12_hours":
        recommendation = "S3 Glacier Deep Archive (Cheapest, 12h wait acceptable)"
    elif file["retrieval_urgency"] == "minutes":
        recommendation = "S3 Glacier Flexible Retrieval (Archived, but extracts in minutes)"
    elif file["retrieval_urgency"] == "immediate":
        recommendation = "S3 Standard (Warm tier, instant millisecond delivery)"
        
    print(f"📄 File: {file['name']}")
    print(f"👉 Target Class: {recommendation}\n")

print("==================================================")
