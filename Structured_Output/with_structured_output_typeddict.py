from langchain_openai import ChatOpenAI

from typing import TypedDict, Annotated, Optional, Literal

model = ChatOpenAI()

class Review(TypedDict):
    key_themes: Annotated[list[str], "write down all the key themes, which are discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "Return sentiment of the review either negative, positive or neutral"]
    pros: Annotated[Optional[list[str]], "Write down all pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write down all cons inside a list"]


structured_model = model.with_structured_output(Review)

result = structured_model.invoke(""" I currently use a MacBook Air (M1, 8GB RAM) and face performance issues while running Docker, development tools, and LLM/RAG workloads.

I want to upgrade to a MacBook Pro with at least 16–32GB RAM and better processing power (M3 Pro/Max) to handle heavy workloads smoothly.

My priority is high performance and future-proofing within a budget of ₹1.8L–₹3L, ensuring no thermal throttling and better multitasking.

""")

print(result)

    
