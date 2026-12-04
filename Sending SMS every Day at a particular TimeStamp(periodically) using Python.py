import os
from twilio.rest import Client
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
api_key_token = os.getenv("Twilio_Auth_Token")
auth_sid = os.getenv("Twilio_Account_SID")
client = Client( auth_sid, api_key_token)

