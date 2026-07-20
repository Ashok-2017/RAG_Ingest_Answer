from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """

LangChain is a framework for building applications powered by large language models (LLMs). It provides tools to connect LLMs with external data sources, APIs, and workflows such as retrieval, memory, and agents. LangChain helps developers create scalable AI applications like chatbots, RAG systems, and automation pipelines efficiently.

"""

# Intialize the splitter

splitter = RecursiveCharacterTextSplitter.from_language(
      language = Language.MARKDOWN,
      chunk_size = 100,
      chunk_overlap = 10,
)

chunks = splitter.split_text(text)

print(chunks)

print(len(chunks)) 
