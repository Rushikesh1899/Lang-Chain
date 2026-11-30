from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-5.5")

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name, age and city of a fictional person \n {format_instruction}",
    input_variables=[],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)
## without chain we have this below code
# prompt = template.format()

# result = model.invoke(prompt)

# finalResult = parser.parse(result.content)

## with chain we have below code

chain = template | model | parser

finalResult = chain.invoke({"character": "fictional"})
print(finalResult)
print(type(finalResult))