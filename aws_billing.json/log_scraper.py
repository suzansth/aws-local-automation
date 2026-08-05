print("==================================================")
print("🔍 AUTOMATED SYSTEM LOG SCRAPER & CLEANER")
print("==================================================")

# A simulated raw, messy system log file from an AWS server
raw_server_logs = [
    "ERROR: 2026-08-05 10:14:02 - Connection timed out on instance i-0123abc456 - retry in 5s",
    "INFO: 2026-08-05 10:15:11 - Database connection established successfully",
    "WARNING: 2026-08-05 10:16:45 - High memory load detected on instance i-9876xyz890 - check specs",
    "CRITICAL: 2026-08-05 10:18:22 - Storage full capacity reached on backup cluster i-5555fff333",
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---

for log in raw_server_logs:
    # 1. Split the messy log line into individual words
    words = log.split()
    
    # 2. Loop through every word INSIDE this specific log line (notice the indentation!)
    for word in words:
        
        # 3. Fix typo: Use startswith to look for the server ID prefix
        if word.startswith("i-"):
            print(f"🖥️  Found Affected AWS Asset: {word}")

print("==================================================")
print("✅ SUCCESS: Messy system logs successfully scraped!")
print("==================================================")
