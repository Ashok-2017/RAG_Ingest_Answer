from langchain_core.documents import Document

from langchain_chroma import Chroma

from langchain_openai import ChatOpenAI, OpenAIEmbeddings

chroma_db = "./chroma_db"


document1 = Document(
        page_content="""
        Virat Kohli is a top-order batsman and former captain of Royal Challengers Bangalore (RCB).
        He is known for his aggressive batting style and consistency in IPL.
        Kohli has scored over 7000 IPL runs and won the Orange Cap multiple times.
        """,
        metadata={
            "player": "Virat Kohli",
            "team": "RCB",
            "role": "Batsman"
        }
    )


document2 = Document(
        page_content="""
        MS Dhoni is the captain of Chennai Super Kings (CSK) and one of the greatest finishers in cricket.
        Known for his calm leadership, Dhoni has led CSK to multiple IPL titles.
        He is also famous for his wicketkeeping skills.
        """,
        metadata={
            "player": "MS Dhoni",
            "team": "CSK",
            "role": "Wicketkeeper-Batsman"
        }
    )


document3= Document(
        page_content="""
        Rohit Sharma is the captain of Mumbai Indians (MI) and one of the most successful IPL captains.
        Under his leadership, MI has won multiple IPL trophies.
        Rohit is known for his elegant batting and ability to score big hundreds.
        """,
        metadata={
            "player": "Rohit Sharma",
            "team": "MI",
            "role": "Batsman"
        }
    )



docs = (document1, document2, document3)

vector_store = Chroma(embedding_function=OpenAIEmbeddings(), persist_directory=chroma_db, collection_name='sample')

v1 = vector_store.add_documents(docs)

print(v1)

v2 = vector_store.get(include=['embeddings', 'documents', 'metadata'])

print(v2)

v3 = vector_store.similarity_search(query='Who among these are a bowler?', k=2)
print(v3)

v4 = vector_store.similarity_search_with_score(query='Who among these are a bowler?', k=2)
print(v4)	



