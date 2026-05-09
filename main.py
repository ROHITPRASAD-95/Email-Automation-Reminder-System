from datetime import datetime
from tabulate import tabulate
import pandas as pd

from src.scheduler import run_scheduler
from src.email_sender import sent_logs

print("="*60)
print("📧 EMAIL AUTOMATION & REMINDER SYSTEM")
print("="*60)

print("🚀 Python Automation Project")
print("📅", datetime.now())

print("="*60)

# Show Contacts
contacts = pd.read_csv("data/contacts.csv")

print("\n✅ CONTACT LIST\n")

print(
    tabulate(
        contacts,
        headers='keys',
        tablefmt='fancy_grid'
    )
)

# Run Scheduler
run_scheduler()

# Report
report_df = pd.DataFrame(sent_logs)

report_df.to_csv(
    "outputs/sent_report.csv",
    index=False
)

print("\n📊 EMAIL DELIVERY REPORT\n")

print(
    tabulate(
        report_df,
        headers='keys',
        tablefmt='fancy_grid'
    )
)

print("\n✅ REPORT GENERATED")