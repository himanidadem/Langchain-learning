from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaLLM
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.output_parsers import StrOutputParser
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
os.environ['LANGSMITH_API_KEY']=os.getenv('LANGSMITH_API_KEY')
os.environ['LANGSMITH_PROJECT']=os.getenv('LANGSMITH_PROJECT')
os.environ['LANGSMITH_TRACING_V2']=os.getenv('LANGSMITH_TRACING_V2')

prompt=ChatPromptTemplate.from_messages(
    [
        ('system','you are a helpful interview practice assistant. Given the role name by the user, give top 20 important interview questions that would most probably be asked in the interview '),
        ('user','Question:{input}')
    ]
)

st.title('Langchain Demo with Llama model')
input_text=st.text_input("What role are you interviewing for?")



llm=OllamaLLM(model='llama3.2:latest')
parser=StrOutputParser()
chain=prompt|llm|parser



if input_text:
    st.write(chain.invoke({input_text}))