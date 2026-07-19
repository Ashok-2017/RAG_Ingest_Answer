from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='../../Downloads/t1.csv')

docs = loader.load()

print(len(docs))
