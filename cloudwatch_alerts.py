print("==================================================")
print("📈 AWS CLOUDWATCH METRIC ALARM SIMULATOR (LOCAL)")
print("==================================================")

# A simulated database return from AWS CloudWatch metrics
cloudwatch_metrics = [
    {"metric_name": "CPUUtilization", "value": 92.5, "unit": "Percent", "resource": "i-011111"},
    {"metric_name": "DiskSpaceUsed", "value": 45.0, "unit": "Percent", "resource": "i-022222"},
    {"metric_name": "NetworkIn", "value": 850.2, "unit": "Megabytes", "resource": "i-033333"},
    {"metric_name": "DiskSpaceUsed", "value": 91.3, "unit": "Percent", "resource": "i-044444"},
]

# --- YOUR INDEPENDENT CODE GOES BELOW THIS LINE ---
for metric in cloudwatch_metrics:

    name = metric["metric_name"]
    val = metric["value"]
    res = metric["resource"]
    unit = metric["unit"]

    if val > 90.0:
        print(f"🚨 ALARM: {name} is critical at {val}% on resource {res}! - Immediate action required.")