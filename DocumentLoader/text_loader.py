from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = "gpt-5.5")

prompt = PromptTemplate(
    template="Write a summary for the following poem \n {poem}",
    input_variables=["poem"]
)

parser = StrOutputParser()

loader = TextLoader("./Utils/testingFileCricket.txt", encoding="utf-8")

docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].metadata)

chain = prompt | model | parser

summary = chain.invoke({"poem": docs[0].page_content})

print(summary)