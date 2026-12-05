from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

document = [
    Document(page_content="LangChain helps developers build LLM application easily"),
    Document(page_content="Chroma is a vector database optimized for LLM-based search"),
    Document(page_content="Embeddings convert text into high-dimensional vectors"),
    Document(page_content="OpenAI provides powerful embedding models"),
]

embedding_model = OpenAIEmbeddings()

vector_store = Chroma.from_documents(
    documents=document,
    embedding=embedding_model,
    collection_name="my_collection"
)

retiever = vector_store.as_retriever(search_kwargs={"k":2})

query = "What is Chroma used for"

result  = retiever.invoke(query)

for i, doc in enumerate(result):
    print(f"\n---Result {i+1}----")
    print(doc.page_content)

