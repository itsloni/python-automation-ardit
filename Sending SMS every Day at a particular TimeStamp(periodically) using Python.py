import os
import time
from twilio.rest import Client
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
api_key_token = os.getenv("Twilio_Auth_Token")
auth_sid = os.getenv("Twilio_Account_SID")
client = Client( auth_sid, api_key_token)

while True:
    date = datetime.now()
    if date.hour == 18 and date.minute == 8:
        message = client.messages.create(
            to=os.getenv("My_Phone_Num"),
            from_=os.getenv("Twilio_From_phone_num"),
            body="sms_internal_alerts"
        )

        print(message.body)
        time.sleep(60)

