import random

class NakaliLLM:

    def __init__(self):
        print("LLM created")

    def predict(self, prompt):
        response_list = [
            "Delhi is the capital of india",
            "IPL is the cricket league",
            "AI stands for artificial intelligence"
        ]

        return {"response": random.choice(response_list)}

llm = NakaliLLM()

# print(llm.predict("what is the capital of india"))

class NakaliPromptTemplate:

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def format(self, input_dict):
        return self.template.format(**input_dict)


# template = NakaliPromptTemplate(
#     template= "Write a poem about {topic}",
#     input_variables=["topic"]
# )

# prompt = template.format({"topic": "india"})

# llm1 = NakaliLLM()

# llm1.predict(prompt)

class NakaliLLMChain():

    def __init__(self, llms, prompt):
        self.llm = llms
        self.prompt = prompt

    def run(self, input_dict):
        final_prompt = self.prompt.format(input_dict)
        result = self.llm.predict(final_prompt)

        return result["response"]

template = NakaliPromptTemplate(
    template= "Write a poem about {topic}",
    input_variables=["topic"]
)

llm2 = NakaliLLM()

chain = NakaliLLMChain(llm, template)

chain.run({"length": "short", "topic": "india"})


