from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatOpenAI(model="gpt-5.5")

# 1st Prompt -> Detail report
temp1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)
#2nd Prompt -> summary

temp2 = PromptTemplate(
    template="Write a 5 line summary on the following text. /n {text}",
    input_variables=["text"]
)

prompt1 = temp1.invoke({"topic": "black hole"})

result  = model.invoke(prompt1)

result1 = prompt2 = temp2.invoke({"text": result.content})

print(result1)



