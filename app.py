from dotenv import load_dotenv
import os
import streamlit as st
from PyPDF2 import PdfReader

from langchain_google_genai import ChatGoogleGenerativeAI

# =========================
# Load Environment Variables
# =========================
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# =========================
# Streamlit Config
# =========================
st.set_page_config(
    page_title="FinSight AI",
    page_icon="📊",
    layout="wide"
)

# =========================
# Custom CSS
# =========================
st.markdown(
    """
    <style>

    .stApp {
        background-color: #0E1117;
        color: white;
    }

    .title {
        font-size: 45px;
        font-weight: bold;
        color: #00FFAA;
        text-align: center;
    }

    .subtitle {
        text-align: center;
        color: #AAAAAA;
        margin-bottom: 30px;
    }

    .stTextInput>div>div>input {
        background-color: #1F2937;
        color: white;
        border-radius: 10px;
    }

    .stButton button {
        background-color: #00FFAA;
        color: black;
        border-radius: 10px;
        font-weight: bold;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# Title
# =========================
st.markdown(
    '<p class="title">📊 FinSight AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">AI Financial Research Q&A Assistant</p>',
    unsafe_allow_html=True
)

# =========================
# PDF Text Extraction
# =========================
def get_pdf_text(pdf_docs):

    text = ""

    for pdf in pdf_docs:

        pdf_reader = PdfReader(pdf)

        for page in pdf_reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    return text

# =========================
# Sidebar Upload
# =========================
with st.sidebar:

    st.title("📂 Upload PDFs")

    pdf_docs = st.file_uploader(
        "Upload Financial PDFs",
        accept_multiple_files=True
    )

    if st.button("Submit & Process"):

        if pdf_docs:

            with st.spinner("Processing PDFs..."):

                raw_text = get_pdf_text(pdf_docs)

                st.session_state.pdf_text = raw_text

                st.success("PDF Processing Completed ✅")

        else:
            st.warning("Please upload PDF files.")

# =========================
# Gemini Model
# =========================
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=GOOGLE_API_KEY
)

# =========================
# Chat History
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================
# Display Chat History
# =========================
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =========================
# Chat Input
# =========================
user_question = st.chat_input(
    "Ask Financial Questions..."
)

# =========================
# Ask Question
# =========================
if user_question:

    # Display User Message
    st.chat_message("user").markdown(user_question)

    # Store User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    # Check PDF Upload
    if "pdf_text" in st.session_state:

        prompt = f"""
You are an AI Financial Research Assistant.

Use the following PDF content to answer the question.

PDF Content:
{st.session_state.pdf_text[:15000]}

Question:
{user_question}

Answer:
"""

        response = model.invoke(prompt)

        answer = response.content

    else:

        answer = "Please upload and process PDFs first."

    # Display Assistant Message
    with st.chat_message("assistant"):

        st.markdown(answer)

    # Store Assistant Message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# =========================
# Footer
# =========================
st.markdown("---")

st.markdown(
    """
    <center>
    <h4>Made with ❤️ using Streamlit + Gemini AI</h4>
    </center>
    """,
    unsafe_allow_html=True
)