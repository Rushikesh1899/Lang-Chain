from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader(file_path="./Utils/dl_notes.pdf")

docs = loader.load()
# text = """
# bolaycha nahi…

# prithvivar gafilpane hidnarya parmeshwarachya patit 
# sura ghopsun tyacha khun karu pahnari manase samor
# vavrat aastana mi bolaycha nahi

# tila mahitiye majya krodhala haat nai pay nai
# lulapangla aahe mi vadaryane ardhavat chirlela
# dukaracha dhat nusta.. gatarat tadfadnara..
# mi paise chorle mi 
# """

splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap=0,
    separator=""
)

# result = splitter.split_text(docs[0].page_content)
result = splitter.split_documents(docs)
print(result[0].page_content)