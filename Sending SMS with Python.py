

# Download the helper library from https://www.twilio.com/docs/python/install
import os
from dotenv import load_dotenv
from twilio.rest import Client
load_dotenv()

# Find your Account SID at twilio.com/console
# Provision API Keys at twilio.com/console/runtime/api-keys
# and set the environment variables. See http://twil.io/secure
# For local testing, you can use your Account SID and Auth token

api_key = os.getenv("Twilio_API_Key")
api_secret = os.getenv("Twilio_Auth_Token")
account_sid = os.getenv("Twilio_Account_SID")
client = Client(account_sid, api_secret)

message = client.messages.create(
    to=os.getenv("My_Phone_Num"),
    from_=os.getenv("Twilio_From_phone_num"),
    body="sms_order_confirmation",
)

print(message.body)
