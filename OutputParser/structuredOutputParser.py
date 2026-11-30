from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers.structured import StructuredOutputParser, ResponseSchema

load_dotenv()

model = ChatOpenAI(model="gpt-5.5")

schema = [
    ResponseSchema(name="Fact_1", description="Fact 1 about the topic"),
    ResponseSchema(name="Fact_2", description="Fact 2 about the topic"),
    ResponseSchema(name="Fact_3", description="Fact 3 about the topic"),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template="Give 3 facts about the {topic} \n {format_instructions}",
    input_variables=["topic"],
    partial_variables={"format_instructions": parser.get_format_instructions}
)
## WITHOUT CHAIN
# prompts = template.invoke({"topic": "Black Hole"})

# result  = model.invoke(prompts)

# finalResult = parser.parse(result.content)

##WITH CHAIN

chain = template | model | parser

finalResult = chain.invoke({"topic": "black hole"})

print(finalResult)
