import os
import resend
from dotenv import load_dotenv

load_dotenv()
class EmailService :

    def __init__(self):
        resend.api_key = os.getenv("RESEND_API_KEY")

    
    async def send_email(self, to : str , token : str) :

        params: resend.Emails.SendParams = {
            "from": "Acme <onboarding@resend.dev>",
            "to": [to],
            "subject": "hello world",
            "html": f"<strong>Sign up using this link ${token}</strong>",
        }

        email = resend.Emails.send(params)
        print(email)
        

