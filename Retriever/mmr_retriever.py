from langchain_openai import OpenAIEmbeddings
from langchain_chroma.vectorstores import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embedding_model = OpenAIEmbeddings()

docs = [
    Document(page_content="LangChain helps developers build LLM application easily"),
    Document(page_content="Chroma is a vector database optimized for LLM-based search"),
    Document(page_content="Embeddings convert text into high-dimensional vectors"),
    Document(page_content="OpenAI provides powerful embedding models"),
    Document(page_content="MMR helps you get diverse results when doing similarity search"),
    Document(page_content="langchain supports Chroma, FAISS, Pinecone, and more."),
]

vector_store = Chroma.from_documents(
    documents=docs,
    embedding=embedding_model,
    collection_name="mycolles"
)

retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k":3, "lamba_mult": 0.5}
)

query = "what is langchain?"

result = retriever.invoke(query)

for i, doc in enumerate(result):
    print(f"\n---Result {i+1}----")
    print(doc.page_content)