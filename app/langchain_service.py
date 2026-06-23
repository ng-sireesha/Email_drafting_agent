from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2"
)

prompt = PromptTemplate(
    template="""
    Generate a professional email.

    Email Type:
    {email_type}

    Purpose:
    {purpose}

    Tone:
    {tone}

    Return only the email.
    """,
    input_variables=[
        "email_type",
        "purpose",
        "tone"
    ]
)

parser = StrOutputParser()

chain = prompt | llm | parser

REVIEW_PROMPT = PromptTemplate(
    template="""
You are an email reviewer.

Review the following email and improve:

- Grammar
- Professionalism
- Clarity
- Formatting

Email:

{email}

Return only the improved email.
""",
    input_variables=["email"]
)

review_chain = REVIEW_PROMPT | llm | parser


def write_email(
    purpose: str,
    tone: str,
    email_type: str
):

    return chain.invoke(
        {
            "purpose": purpose,
            "tone": tone,
            "email_type": email_type
        }
    )


def review_email(email: str):

    return review_chain.invoke(
        {
            "email": email
        }
    )


def generate_email_workflow(
    purpose: str,
    tone: str,
    email_type: str
):

    draft = write_email(
        purpose,
        tone,
        email_type
    )

    final_email = review_email(
        draft
    )

    return final_email