from langchain_community.document_loaders import WebBaseLoader

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

url = 'https://github.com/Ashok-2017/RAG_Ingest_Answer'

loader = WebBaseLoader(url)

docs = loader.load()

print(len(docs))

print(docs[0].page_content)

model = ChatOpenAI()

prompt = PromptTemplate(
    template='Answer the following question \n {question} - \n {text}',
    input_variable = ['text']

)

parser = StrOutputParser()

chain = prompt | model | parser

chain.invoke({'question':'', 'text':docs[0].page_content})



