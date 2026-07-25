from langchain_community.vectorstores import FAISS

from langchain_openai import OpenAIEmbeddings

from langchain_core.documents import Document

from langchain_openai import ChatOpenAI

from langchain.retrievers.multi_query import MultiQueryRetriever

documents = [
   Document(page_content="Langchain helps developers", metadata={"source": "H1"}),
   Document(page_content="Chroma is a vector database optimized for the LLM based search", metadata={"source": "H2"}),
   Document(page_content="Embedding convert text into high dimesional vectors", metadata={"source": "H3"}),
   Document(page_content="OpenAI provides powerful embedding roles", metadata={"source": "H4"}), 
]

embedding_model = OpenAIEmbeddings()

# Create FAISS Vector store

vector_store = FAISS.from_documents(documents=documents, embedding=embedding_model)


# Create Retrievers

similarity_retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={"k": 2})

multiquery_retriever = MultiQueryRetriever.from_llm(retriever=vector_store.as_retriever(search_kwargs={"k": 5}), llm=ChatOpenAI(model="gpt-3.5-turbo"))

query = "How to maintain langchain?"

# Retrieve results

similarity_results = similarity_retriever.invoke(query)

multiquery_results = multiquery_retriever.invoke(query)


for i, doc in enumerate(multiquery_results):
    print(f" \n --- Result {i+1} --- ")
    print(doc.page_content)	


