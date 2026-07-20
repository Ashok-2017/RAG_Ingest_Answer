from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

from typing import TypedDict

load_dotenv()

model = ChatOpenAI()

class Review(TypedDict):
    summary: str
    sentiment: str

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(" I designed a structured RAG pipeline where outputs are validated using Pydantic schemas, and retrieval quality is evaluated using MRR and NDCG metrics.")

print(result)

print(result['summary'])

print(result['sentiment'])
