from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os
from dotenv import load_dotenv


#langsmith tracking'

os.environ["LangChain_Api_Key"] = os.getenv("langchain_api_key")
os.envirno["Langchaing_Tracing_V2"] = "true"


#creating chat model

prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant and Please provide information to the user."),
        ("user","Question: {question}")
    ]
)

#streamlit framework
st.title("LANGCHAIN CHATBOT WITH llama2 API")
INPUT_TEXT = st.text_input("fIND YOUR ANSWER HERE")

#open AI LLM call
llm = Ollama(model="llama2")
output_parser = StrOutputParser()

#chain
chain= prompt | llm | output_parser

if INPUT_TEXT:
    st.write(chain.invoke({"question": INPUT_TEXT}))
    