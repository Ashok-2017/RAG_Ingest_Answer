from langchain_community.retrievers import WikipediaRetriever

import wikipedia

wikipedia.set_lang("en")
wikipedia.set_rate_limiting(True)

retriever = WikipediaRetriever(top_k_results=2, lang="en")

query = "Explain about the forward Deployed Engineer roles"

try:
    docs = retriever.invoke(query)

except Exception as e:
    print("Wikepedia error:", e)
    docs = []


for i, doc in enumerate(docs):
    print(f"\n --- Result {i+1} ---")
    print(f"Content:\n {docs.page_content} ...") 
