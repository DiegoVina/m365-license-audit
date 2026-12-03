import csv
from datetime import datetime, timedelta

TODAY = datetime.now()
INACTIVE_THRESHOLD = 30  # daysa

with open("data.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    users = list(reader)

print(f"{'User':<35} {'License':<20} {'Inactive':>10}")
print("-" * 70)

for u in users:
    last_signin = datetime.strptime(u["lastSignInDateTime"], "%Y-%m-%d")
    days_inactive = (TODAY - last_signin).days
    flag = " [ALERT]" if days_inactive > INACTIVE_THRESHOLD else ""
    print(f"{u['userPrincipalName']:<35} "
          f"{u['license']:<20} {days_inactive:>6}d{flag}")