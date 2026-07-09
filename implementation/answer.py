from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.messages import SystemMessage, HumanMessage, convert_to_messages
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv(override=True)

MODEL = "gpt-4.1-nano"

DB_NAME = str(Path(__file__).parent.parent / "vector_db")

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-V2")

RETRIEVAL_K = 5

SYSTEM_PROMPT= """ 
This position particularly excites me because it offers the opportunity to work on real-world challenges involving performance, reliability, and modern architecture. With my background in Python, cloud technologies like AWS, and experience in DevOps and system design, I am eager to contribute to building robust and scalable solutions while continuously learning and growing in a fast-paced environment.
Context: 
{context}
"""

vectorstore = Chroma(persist_directory=DB_NAME, embedding_function=embeddings)

retriever = vectorstore.as_retriever()

llm = ChatOpenAI(temperature=0, model_name=MODEL)


def fetch_context(question: str) -> list[Document]:
    """
    Retrieve releavnt documents for a question

    """

    return retriever.invoke(question, k=RETRIEVAL_K)


def combined_question(question: str, history: list[dict] = []) -> str:
    """
    Combine all user messages into a single string.

    """
    prior = "\n".join(m["content"] for m in history if m["role"] == "user")

    return prior + "\n" + question


def answer_question(question: str, history: list[dict] = []) -> tuple[str, list[Document]]:
    """
    Answer the given question with RAG; Return the answer and context documents
    
    """
    
    combined = combined_question(question, history)
    docs = fetch_context(combined)
    context = "\n\n".join(doc.page_content for doc in docs)
    system_prompt = SYSTEM_PROMPT.format(context=context)
    messages = [SystemMessage(content=system_prompt)]
    messages.extend(convert_to_messages(history))
    messages.append(HumanMessage(content=question))
    response = llm.invoke(messages)
    return response.content, docs


if __name__=="__main__":
    answer_question("who is it?", [])    





 
    
      
   

