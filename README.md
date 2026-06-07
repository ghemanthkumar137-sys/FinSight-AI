#  FinSight AI – Financial Research Assistant

##  Overview

FinSight AI is an AI-powered Financial Research Assistant that enables users to upload financial documents (PDFs) and ask questions in natural language.

The application uses Google's Gemini Large Language Model (LLM) to analyze uploaded financial reports and provide intelligent, context-aware answers, helping users quickly extract insights from lengthy documents.

---

##  Problem Statement

Financial reports and annual statements often contain hundreds of pages of information.

Manually searching through these documents is:

* Time-consuming
* Error-prone
* Inefficient for decision-making

FinSight AI solves this problem by allowing users to interact with financial documents using simple natural language queries.

---

##  Solution

The system allows users to:

1. Upload one or more financial PDF documents.
2. Extract text from uploaded PDFs.
3. Ask questions about the uploaded reports.
4. Receive AI-generated answers based on document content.

This significantly reduces the time required to analyze financial information.

---

##  Features

###  PDF Upload

* Upload multiple financial reports.
* Automatic text extraction from PDFs.

###  AI-Powered Question Answering

* Ask questions in plain English.
* Get context-aware answers from uploaded documents.

###  Interactive Chat Interface

* Clean Streamlit chat UI.
* Maintains conversation history during the session.

###  Fast Responses

* Powered by Gemini 2.5 Flash.
* Low-latency document analysis.

###  Modern UI

* Dark theme interface.
* Responsive design.
* User-friendly experience.

---

##  System Architecture

User Uploads PDF
│
▼
PDF Text Extraction
(PyPDF2)
│
▼
Prompt Creation
│
▼
Gemini 2.5 Flash LLM
│
▼
AI Generated Answer
│
▼
Streamlit Interface

---

##  Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### Generative AI

* Google Gemini 2.5 Flash

### Frameworks & Libraries

* LangChain
* LangChain Google GenAI
* PyPDF2
* Python Dotenv

### Deployment

* Streamlit Cloud
* Local Deployment

---

##  Project Structure

FinSight-AI/

├── app.py

├── requirements.txt

├── .env

├── .gitignore

└── README.md

---

##  Installation

### Clone Repository

git clone https://github.com/yourusername/FinSight-AI.git

cd FinSight-AI

### Create Virtual Environment

python -m venv venv

### Activate Environment

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

---

##  Environment Variables

Create a `.env` file in the project root:

GOOGLE_API_KEY=your_gemini_api_key

---

##  Run Application

streamlit run app.py

The application will open in your browser automatically.

---

##  Demo Workflow

1. Upload Financial PDFs
2. Click "Submit & Process"
3. Ask financial questions
4. Receive AI-generated insights

---

##  Example Questions

* What is the company's total revenue?
* What are the major financial risks mentioned?
* Summarize the annual report.
* What is the net profit margin?
* List key investment opportunities.

---

##  Skills Demonstrated

### Generative AI

* Prompt Engineering
* LLM Integration
* Gemini API

### Python Development

* API Integration
* Environment Management
* Modular Programming

### Data Processing

* PDF Parsing
* Text Extraction
* Document Analysis

### Application Development

* Streamlit
* Interactive User Interfaces
* Session Management

---

##  Future Improvements

* Retrieval-Augmented Generation (RAG)
* FAISS Vector Database
* Semantic Search
* Financial Report Summarization
* Multi-Document Comparison
* PDF Highlight Referencing
* Chat Memory Persistence
* Cloud Deployment

---

##  Author

Hemanth Kumar

Aspiring Data Scientist | Machine Learning Engineer | Generative AI Enthusiast


Please consider giving the repository a star.
