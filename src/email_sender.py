from datetime import datetime
from colorama import Fore, Style
import time

from src.logger import log_info, log_error

sent_logs = []
failed_logs = []

DRY_RUN = True

def send_email(name, email, reminder, template):

    try:

        personalized_email = template.format(
            name=name,
            reminder=reminder
        )

        print(Fore.CYAN + "="*60)
        print(f"📨 Sending Email To: {email}")
        print("="*60)

        time.sleep(1)

        print(Fore.GREEN + "✅ EMAIL SENT SUCCESSFULLY\n")

        print(Style.RESET_ALL)

        log_info(f"Email sent to {email}")

        sent_logs.append({
            "name": name,
            "email": email,
            "status": "SUCCESS",
            "time": datetime.now()
        })

    except Exception as e:

        print(Fore.RED + f"❌ FAILED: {email}")

        log_error(str(e))

        failed_logs.append({
            "email": email,
            "error": str(e)
        })