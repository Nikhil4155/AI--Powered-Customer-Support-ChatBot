# 🤖 Customer Support Chatbot (AI-Powered)

A fully dynamic, AI-powered customer support chatbot built using **Streamlit** and the **Groq LLaMA 3.1 model**.  
The chatbot provides real-time, context-aware responses through a modern and user-friendly web interface.

---

## 📌 Project Overview

This project implements an intelligent customer support chatbot capable of handling a wide range of user queries in natural language.  
Unlike traditional rule-based or FAQ-driven bots, this chatbot relies entirely on a **Large Language Model (LLM)** to generate human-like, context-aware responses.

The application runs as a web app using **Streamlit**, making it easy to deploy, test, and demonstrate.

---

## ✨ Key Features

- **100% Dynamic Input & Output**  
  All responses are generated dynamically by the AI model with no hardcoded rules or keyword matching.

- **Context-Aware Conversations**  
  Maintains conversation history to support coherent multi-turn interactions.

- **Modern Streamlit UI**  
  Custom theme, chat bubbles, loading spinner, and clean layout for improved user experience.

- **Secure API Key Handling**  
  Sensitive credentials are managed using environment variables and excluded from version control.

- **Chat History Download**  
  Allows users to download the conversation history in CSV format.

- **Web-Based Interface**  
  Accessible via a browser using Streamlit.

---

## 🛠️ Tech Stack

- **Language:** Python  
- **Frontend / UI:** Streamlit  
- **AI Model:** Groq LLaMA 3.1  
- **API Integration:** Groq API  
- **Environment Management:** python-dotenv  
- **Version Control:** Git & GitHub  

---

## 📁 Project Structure

CUSTOMER_SUPPORT_CHATBOT/
│
├── app.py                     # Streamlit application entry point
├── chatbot.py                 # AI chatbot logic
├── requirements.txt           # Project dependencies
├── .gitignore                 # Ignored files and folders
├── .env                       # Environment variables (not pushed to GitHub)
│
├── .streamlit/
│   └── config.toml            # Streamlit UI configuration
│
├── screenshots/
│   ├── chatbot_ui1.png        # Chatbot UI screenshot
│   └── chatbot_ui2.png        # Chatbot UI screenshot
│
└── venv/                      # Virtual environment (local only)



---

## 🚀 Getting Started

Follow the steps below to run the project locally.

- **Clone the Repository**  
git clone https://github.com/AashishPoddar/FUTURE_ML_03.git
cd FUTURE_ML_03

- **Create a Virtual Environment**  
python -m venv venv

- **Activate the virtual environment (Windows)**
venv\Scripts\activate

- **Install Required Dependencies** 
pip install -r requirements.txt

- **Create environment file for API key**
echo GROQ_API_KEY=your_groq_api_key_here > .env

- **Run the Streamlit Application**  
streamlit run app.py


