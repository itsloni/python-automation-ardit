import os
import time
from twilio.rest import Client
from dotenv import load_dotenv
load_dotenv()

api_token = os.getenv("Twilio_Auth_Token")
twilio_SID = os.getenv("Twilio_Account_SID")
client = Client(twilio_SID, api_token)

while True:
    message = client.messages.create( #This single call is EXACTLY what sends the SMS Immediately from line 12-15
        to=os.getenv("My_Phone_Num"),
        from_=os.getenv("Twilio_From_phone_num"),
        body="sms_internal_alerts"
    )

    print(message.body) # This prints the message in your terminal ust for you to see it. Without this, the message still send normally
    print(message.sid) # This is just an SMS MESSAGE identifier created per message sent. you're just printing it to see it. The sms identifier is created normally without it being printed.
    time.sleep(60)

