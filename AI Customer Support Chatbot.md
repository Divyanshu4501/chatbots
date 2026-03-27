# AI Customer Support Chatbot

A simple conversational chatbot built with LangChain, OpenAI, and Streamlit. It simulates a customer support assistant with conversational memory.

## Features

* Chat-style interface using Streamlit
* Maintains conversation context using `MessagesPlaceholder`
* Real-time responses via OpenAI
* Clean and minimal LangChain-based pipeline

## Tech Stack

* Python
* LangChain
* OpenAI API
* Streamlit

## Setup

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
pip install -r requirements.txt
```

Create a `.env` file:

```bash
OPENAI_API_KEY=your_api_key_here
```

## Run

```bash
streamlit run chatbot.py
```

Open: http://localhost:8501

## Structure

```
chatbot.py
requirements.txt
README.md
```

