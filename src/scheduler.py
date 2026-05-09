import pandas as pd

from src.email_sender import send_email
from src.template_loader import load_template

def run_scheduler():

    contacts = pd.read_csv("data/contacts.csv")
    reminders = pd.read_csv("data/reminders.csv")

    template = load_template(
        "templates/reminder_template.txt"
    )

    print("\n🚀 STARTING EMAIL AUTOMATION...\n")

    for _, row in reminders.iterrows():

        contact = contacts[
            contacts['id'] == row['contact_id']
        ]

        if not contact.empty:

            name = contact.iloc[0]['name']
            email = contact.iloc[0]['email']

            send_email(
                name,
                email,
                row['reminder'],
                template
            )