from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path="./DocumentLoader/Books",
    glob="*.pdf",
    loader_cls= PyPDFLoader
)

# docs = loader.load()

docs = loader.lazy_load()

# print(docs)

for doc in docs:
    print(doc.metadata)