print("==================================================")
print("🚀 AWS CLOUDFRONT CDN CACHE OPTIMIZER (OFFLINE)")
print("==================================================")

# Simulated return data tracking user requests and their target asset types
user_requests = [
    {"user_location": "New York", "asset_type": "video_file", "size_mb": 120},
    {"user_location": "Tokyo", "asset_type": "database_query", "size_mb": 0.01},
    {"user_location": "London", "asset_type": "image_file", "size_mb": 5},
    {"user_location": "Osaka", "asset_type": "database_query", "size_mb": 0.02},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for request in user_requests:
    if request["asset_type"] == "video_file" or request["asset_type"] == "image_file":
        print(f"⚡ PERFORMANCE BOOST: Route {request['user_location']} to an AWS Edge Location for caching!")