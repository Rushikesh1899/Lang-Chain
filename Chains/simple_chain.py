from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI(model = "gpt-5.5")

prompt = PromptTemplate(
    template="Generates 5 intresting facts about {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | model | parser

result  = chain.invoke({"topic": "cricket"})

print(result)

chain.get_graph().print_ascii()