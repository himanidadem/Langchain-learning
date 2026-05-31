from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langserve import add_routes

load_dotenv()

prompt=ChatPromptTemplate.from_messages([
    ('system','You are a translater, so translate this this text into {language} language'),
    ('human','{human_input}')
])
llm=ChatGroq(model='meta-llama/llama-4-scout-17b-16e-instruct')
parser=StrOutputParser()
chain=prompt|llm|parser
# chain.invoke({'input':'My name is Himani'})


#App definition
app=FastAPI(
    title='Langchain Server',
    version='1',
    description='Simple RAG pipline using FastAPI'

)

add_routes(
    app,
    chain,
    path='/chain'
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host='127.0.0.1',port=8000)