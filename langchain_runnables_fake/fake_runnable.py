import random

class NakliLLM:

    def __init__(self):
        print('LLM created')

    def predict(self, prompt):
        response_list = [
            'Delhi is the capital of India',
            'IPL is a cricket league',
            'AI stands for Artificial Intelligence'
        ]
        return {'response': random.choice(response_list)}


class NakliPromptTemplate:

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables   # the screenshot cuts off at "inp"

    def format(self, input_dict):
        return self.template.format(**input_dict)


template = NakliPromptTemplate(
    template='Write a {length} poem about {topic}',
    input_variables=['length', 'topic']
)

prompt = template.format({'length': 'short', 'topic': 'india'})

llm = NakliLLM()
print(llm.predict(prompt))

## abhi tk do components bane hai, jo alag hai

class NakliLLMChain:

    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt

    def run(self, input_dict):
        final_prompt = self.prompt.format(input_dict)
        result = self.llm.predict(final_prompt)
        return result['response']



template = NakliPromptTemplate(
    template='Write a {length} poem about {topic}',
    input_variables=['length', 'topic']
)

llm = NakliLLM()
# output: LLM created

chain = NakliLLMChain(llm, template)

chain.run({'length': 'short', 'topic': 'india'})
# output: 'AI stands for Artificial Intelligence'

# but this normal chain is not flexible. for ex if we want to give sequential prompts to llms
# currently llm vali class se interact karne ka tareeka is just through predict fn and format through template

# so stadardized components with the help of runnables