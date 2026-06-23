import streamlit as st
import requests
if "email_history" not in st.session_state:
    st.session_state.email_history = []

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Email Drafting Agent",
    page_icon="📧"
)

st.title("📧 Email Drafting Agent")
st.sidebar.title("Email History")

purpose = st.text_area(
    "Enter Email Purpose",
    placeholder="Example: Request leave for 2 days"
)
tone = st.selectbox(
    "Select Tone",
    [
        "Professional",
        "Formal",
        "Friendly",
        "Follow-up"
    ]
)

generate_button = st.button("Generate Email")

if generate_button:

    if not purpose.strip():
        st.warning("Please enter an email purpose.")
        st.stop()

    payload = {
    "purpose": purpose,
    "tone": tone
}

    with st.spinner("Generating email..."):

        response = requests.post(
            f"{API_URL}/generate-email",
            json=payload
    )

    result = response.json()
    st.success(
    f"Agent detected: {result['detected_type']}"
)
    st.session_state.email_history.append(
    {
        "purpose": purpose,
        "email": result["email"]
    }
)

    st.subheader("Generated Email")

    st.text_area(
        "Email Output",
        result["email"],
        height=300
    )
    st.download_button(
    label="Download Email",
    data=result["email"],
    file_name="generated_email.txt",
    mime="text/plain"
    )
    for idx, item in enumerate(
    reversed(st.session_state.email_history),
    start=1
):
         st.sidebar.write(
        f"{idx}. {item['purpose'][:30]}"
    )