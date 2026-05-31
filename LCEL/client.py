import requests
import streamlit as st

def get_groq_response(language,human_input):
    json_body={
        'input':{
                    'language':language,
                    'human_input':human_input
        },
        'config':{},
        'kwargs':{}
    }

    response=requests.post(url='http://127.0.0.1:8000/chain/invoke',json=json_body)
    return response.json()['output']

st.title("Client Side UI-LLM Language Translator")
language=st.text_input("Target Language")
human_input=st.text_input("Text to Translate")

if language and human_input:
    st.write(get_groq_response(language,human_input))