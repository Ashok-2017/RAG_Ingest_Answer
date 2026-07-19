from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    
    path='../../Downloads/',
    glob='*.pdf',
    loader_cls=PyPDFLoader

)

docs = loader.load()

docs1 = loader.lazy_load()

docs1 = list(docs1)

print(docs[10].page_content)

print(docs1[0].page_content)

for document in docs1:
    print(document.metadata)   
