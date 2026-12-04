from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

doc1 = Document(
    page_content="Ruturaj Gaikwad is a right-handed top-order batter known for his elegant stroke play and consistency.",
    metadata={"team": "Chennai super kings(CSK)"}
)
doc2 = Document(
    page_content="Rohit Sharma is a right-handed opening batter famous for his timing, pull shots and six-hitting ability.",
    metadata={"team": "Mumbai Indians (MI)"}
)
doc3 = Document(
    page_content="Virat Kohli is a right-handed top-order batter known for his consistency and excellent chasing ability.",
    metadata={"team": "Royal Challengers Bengaluru (RCB)"}
)
doc4 = Document(
    page_content="Rinku Singh is a left-handed middle-order batter famous for his finishing skills and ability to perform under pressure.",
    metadata={"team": "Kolkata Knight Riders (KKR)"}
)
doc5 = Document(
    page_content="Abhishek Sharma is a left-handed opening batter known for his aggressive batting and explosive powerplay performances.",
    metadata={"team": "Sunrisers Hyderabad (SRH)"}
)

docs = [doc1, doc2, doc3, doc4, doc5]

vector_store = Chroma(
    embedding_function=OpenAIEmbeddings(),
    persist_directory="chroma_db",
    collection_name="sample"
)

# vector_store.add_documents(docs)

see = vector_store.get(include=["embeddings", "documents", "metadatas"])

# print(see)

result = vector_store.similarity_search(
    query="who among these are a bowler?",
    k=1
)

# print(result)

updateDoc1 = Document(
    page_content="Virat Kohli is now retaired from the IPL.",
    metadata={"team": "Royal Challengers Bengaluru (RCB)"}
)

vector_store.update_document(document_id="6bb7914e-be09-4264-865e-5ebc383da00a", document=updateDoc1)
seeAgain = vector_store.get(include=["embeddings", "documents", "metadatas"])

# print(seeAgain)

vector_store.delete(ids=["6bb7914e-be09-4264-865e-5ebc383da00a"])

seeAgain1 = vector_store.get(include=["embeddings", "documents", "metadatas"])

print(seeAgain1)