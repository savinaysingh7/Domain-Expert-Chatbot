from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

st.header("Domain Expert Chatbot")

domain = st.selectbox("Select a domain", [
    "Health Care",
    "Technology",
    "Finance",
    "Education",
    "Legal"
])

user_input = st.text_input("Enter your question:")

if st.button("Submit") and user_input:
    model = ChatAnthropic(model="claude-haiku-4-5")

    chat_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful {domain} expert."),
        ("human", "Tell me something about the {topic}")
    ])

    chain = chat_prompt | model | StrOutputParser()
    result = chain.invoke({"domain": domain, "topic": user_input})

    st.write(result)
