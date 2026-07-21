from langchain_community.vectorstores import Chroma

from langchain_openai import OpenAIEmbeddings

from langchain_core.documents import Document

documents = [
   Document(page_content="Langchain helps developers"),
   Document(page_content="Chroma is a vector database optimized for the LLM based search"),
   Document(page_content="Embedding convert text into high dimesional vectors"),
   Document(page_content="OpenAI provides powerful embedding roles"), 
]

embedding_model = OpenAIEmbeddings()

# Create chroma store in memory

vectorstore = Chroma.from_documents(documents=documents, embedding=embedding_model, collection_name="my_collection")

# Convert vectorstore into a retriever

retriever = vectorstore.as_retriever(search_kwargs={"k":2})

query = "what is chroma used for"

results = retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"\n --- Result {i+1} ---")
    print(doc.page_content)


results1 = vectorstore.similarity_search(query, k=2)

for i, doc in enumerate(results1):
    print(f"\n --- Result  {i+1} --- ")
    print(doc.page_content)


