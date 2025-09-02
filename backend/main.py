import os
from fastapi import Depends, FastAPI, Response
from fastapi.responses import RedirectResponse
import jwt
from dotenv import load_dotenv
import resend


load_dotenv()

from mail.main import EmailService
from models.auth import SignUpModel

app = FastAPI()

secret = os.getenv("JWT_SECRET") 

@app.get("/")
def test() :
    return {
        "message" : "hello"
    }

def get_email_service() :
    return EmailService()



@app.post("/signup")
async def sign_up(auth_detail : SignUpModel,email_service : EmailService = Depends(get_email_service)) :

    payload = {
        "email" : auth_detail.email
    }
    token = jwt.encode(payload,secret,"HS256")


    try :
        email_service.send_email(auth_detail.email,token)
    except :
        print(f"Sign up using this link ${token}",)
    

    return {
        "token" : token
    }

@app.post("/signin")
async def sign_up(auth_detail : SignUpModel,email_service : EmailService = Depends(get_email_service)) :

    payload = {
        "email" : auth_detail.email
    }
    token = jwt.encode(payload,secret,"HS256")


    try :
        await email_service.send_email(auth_detail.email,token)
    except :
        print(f"Sign up using this link ${token}",)
    

    return {
        "token" : token
    }

@app.get("/signin/post")
async def verify(token : str,response : Response) :
    payload = jwt.decode(token,secret,"HS256")
    user = SignUpModel(**payload)
    email = user.email

    response = RedirectResponse(
        url="http://localhost:5173",
        status_code=307
    )

    response.set_cookie(
        key = "token",
        value= email,
        httponly=True
    )
    return response