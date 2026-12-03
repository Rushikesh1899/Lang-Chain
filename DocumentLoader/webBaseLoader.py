from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.5")

prompt = PromptTemplate(
    template="tell me the specification of the product \n {product}",
    input_variables=["product"]
)

parser = StrOutputParser()

url = "https://www.flipkart.com/apple-macbook-air-m5-2026-m5-16-gb-512-gb-ssd-tahoe-mdhh4hn-a/p/itm5a19d35343c46?pid=COMHZQX48T78QSFH&lid=LSTCOMHZQX48T78QSFHBWJIEQ&marketplace=FLIPKART&q=macbook+air&store=6bo%2Fb5g&srno=s_1_1&otracker=search&otracker1=search&fm=organic&iid=94f3c178-b916-40c2-b4b7-4def5f314577.COMHZQX48T78QSFH.SEARCH&ppt=None&ppn=None&ssid=5vz6fhuf4w0000001796303263173&qH=b61d62051d5441f9&ov_redirect=true"
loader = WebBaseLoader(url)

docs = loader.load()

# print(len(docs))
# print(docs[0].page_content)

chain = prompt | model | parser

result = chain.invoke({"product": docs[0].page_content})

print(result)