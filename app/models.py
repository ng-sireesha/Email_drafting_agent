from pydantic import BaseModel


class EmailRequest(BaseModel):
    purpose: str
    tone: str = "Professional"

class EmailResponse(BaseModel):
    email: str
    detected_type: str