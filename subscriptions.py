import pandas as pd
import smtplib
from email.mime.text import MIMEText
from datetime import datetime, timedelta
import os

df = pd.read_csv('dogadjaji.csv')
print("CSV uspjesno otvoren")

counter = 0
today = datetime.today()
to_email = os.getenv("TO_EMAIL")
from_email = os.getenv('FROM_EMAIL')
from_password = os.getenv('FROM_PASSWORD')

def send_email(to_email, subject, message):

    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = to_email

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_email, from_password)
        server.sendmail(from_email, to_email, msg.as_string())
        server.quit()
        print(f"Email poslat ka {to_email}")
    except Exception as e:
        print(f"Greska pri slanju: {e}")

def create_message(subscription_name, price):
    return f"Podsjetnik: Subskripcija za {subscription_name} je brzo. Cijena je {price}."

for index, row in df.iterrows():
    remind_day = row['remind_day_of_month']
    remind_days_before = row['remind_days_before']
    
    reminder_date = datetime(today.year, today.month, remind_day) - timedelta(days=remind_days_before)

    if today.date() == reminder_date.date():
        counter += 1
        message = create_message(row['subscription_name'], row['price'])
        send_email(to_email, 'Napomena subskripcije', message)

print(f'Poslato je {counter} emailova za napomenu')