from typing import TypedDict, Annotated, Optional, Literal

from langchain_openai import ChatOpenAI

from pydantic import BaseModel, Field


model = ChatOpenAI()

class review(BaseModel):
    key_themes: list[str] = Field(description="Write down all the key themes discussed in the review in a list")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos", "neg"] = Field(description="Return sentiment of the review either negative, positive or neutral")
    pros: Optional[list[str]] = Field(default=None, description="Write down all the pros inside a list")
    cons: Optional[list[str]] = Field(default=None, description="Write down all the cons inside a list")


    name: Annotated[Optional[str], "write the name of reviewer"]

structured_model = model.with_structured_output(review)

result = structured_model.invoke(""" I specialize in deploying AI systems (RAG pipelines) into production, optimizing retrieval quality using MRR/NDCG, and debugging end-to-end issues across infrastructure and application layers.
Review by Ashok
"""

)

print(result.name)	


