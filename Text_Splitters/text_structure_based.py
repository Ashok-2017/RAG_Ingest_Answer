from langchain_text_splitters import RecursiveCharacterTextSplitter 

text = """

LangChain is a framework for building applications powered by large language models (LLMs). It provides tools to connect LLMs with external data sources, APIs, and workflows such as retrieval, memory, and agents. LangChain helps developers create scalable AI applications like chatbots, RAG systems, and automation pipelines efficiently.

"""

splitter = RecursiveCharacterTextSplitter(
      chunk_size=100,
      chunk_overlap=0,
)

chunks = splitter.split_text(text)

print(len(chunks))

print(chunks)


