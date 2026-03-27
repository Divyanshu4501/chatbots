import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

# load env
load_dotenv()

# model
model = ChatOpenAI()

# prompt
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# chain
chain = chat_template | model

# session memory (IMPORTANT)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# UI
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title(" Customer Support AI")

# display previous messages
for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    else:
        st.chat_message("assistant").write(msg.content)

# input box
query = st.chat_input("Type your message...")

if query:
    # show user message instantlys
    st.chat_message("user").write(query)

    # get response
    response = chain.invoke({
        "chat_history": st.session_state.chat_history,
        "query": query
    })

    # show AI response
    st.chat_message("assistant").write(response.content)

    # update memory
    st.session_state.chat_history.append(HumanMessage(content=query))
    st.session_state.chat_history.append(AIMessage(content=response.content))
