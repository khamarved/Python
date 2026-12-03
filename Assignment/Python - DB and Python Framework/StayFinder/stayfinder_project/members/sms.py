
import os
from twilio.rest import Client


def send_sms(to_number, text):

    sid = os.environ.get("TWILIO_ACCOUNT_SID")
    token = os.environ.get("TWILIO_AUTH_TOKEN")
    from_number = os.environ.get("TWILIO_FROM")

    if sid and token and from_number:

        client = Client(sid, token)

        message = client.messages.create(
            to=to_number,
            from_=from_number,
            body=text
        )

        print("SMS sent successfully.")

    else:
        print(f"SMS fallback to {to_number}: {text}")
