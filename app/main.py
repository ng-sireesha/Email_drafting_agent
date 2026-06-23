from fastapi import FastAPI
from app.models import EmailRequest, EmailResponse
from app.email_service import detect_email_type
from app.langchain_service import generate_email_workflow

app = FastAPI(
    title="Email Drafting Agent"
)


@app.get("/")
def home():
    return {
        "message": "Email Drafting Agent is running"
    }


@app.post(
    "/generate-email",
    response_model=EmailResponse
)
def create_email(request: EmailRequest):

    email_type = detect_email_type(
        request.purpose
    )

    email = generate_email_workflow(
        purpose=request.purpose,
        tone=request.tone,
        email_type=email_type
    )

    response = {
        "email": email,
        "detected_type": email_type
    }

    return response


@app.get("/test")
def test():
    return {
        "status": "API is working"
    }