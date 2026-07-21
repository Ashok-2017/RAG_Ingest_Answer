from langchain_community.vectorstores import FAISS

from langchain_openai import OpenAIEmbeddings

from langchain_core.documents import Document


# Intialize OpenAI embeddings

embedding_model = OpenAIEmbeddings()


documents = [
   Document(page_content="Langchain helps developers"),
   Document(page_content="Chroma is a vector database optimized for the LLM based search"),
   Document(page_content="Embedding convert text into high dimesional vectors"),
   Document(page_content="OpenAI provides powerful embedding roles"), 
]


vectorstore = FAISS.from_documents(documents=documents,embedding=embedding_model)


# Enable MMR in the retriever

retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 3, "lambda_mult": 1}) # k= top results, lambda_mult = relevance-diversity balance

query = "what is langchain?"
results = retriever.invoke(query)


for i, doc in enumerate(results):
    print(f" \n --- Result {i+1} ---")
    print(doc.page_content)
