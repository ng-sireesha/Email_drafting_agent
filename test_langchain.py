from app.langchain_service import generate_email_langchain

result = generate_email_langchain(
    purpose="Need leave tomorrow due to fever",
    tone="Professional",
    email_type="Leave Request"
)

print(result)