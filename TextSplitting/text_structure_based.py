from langchain_text_splitters import RecursiveCharacterTextSplitter


text = """bolaycha nahi…

prithvivar gafilpane hidnarya parmeshwarachya patit 
sura ghopsun tyacha khun karu pahnari manase samor
vavrat aastana mi bolaycha nahi

tila mahitiye majya krodhala haat nai pay nai
lulapangla aahe mi vadaryane ardhavat chirlela
dukaracha dhat nusta.. gatarat tadfadnara..
mi paise chorle mi"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap=0,
)

chunk = splitter.split_text(text)

print(len(chunk))
print(chunk)