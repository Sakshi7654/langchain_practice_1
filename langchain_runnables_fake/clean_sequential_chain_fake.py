from abc import ABC, abstractmethod

# 1. Common interface: every component must have invoke()
class Runnable(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass


# 2. Dummy components
class NakliPromptTemplate(Runnable):
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def invoke(self, input_data):
        # if a plain string arrives and there is one variable, wrap it
        if isinstance(input_data, str):
            input_data = {self.input_variables[0]: input_data}
        return self.template.format(**input_data)


class NakliLLM(Runnable):
    def __init__(self):
        print('LLM created')

    def invoke(self, prompt):
        # fake answer that shows what it received
        return {'response': f'[LLM answer based on: "{prompt[:40]}..."]'}


class NakliStrOutputParser(Runnable):
    def invoke(self, input_data):
        return input_data['response']


# 3. The connector: runs steps one after another
class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data):     # becasue of this loop, we can pass 2 chains also bcz ek ka output dusre ka input
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)
            print(f'{type(runnable).__name__} -> {input_data}')   # see each step
        return input_data


# 4. Build the sequential chain: report first, then summary of that report
template1 = NakliPromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

template2 = NakliPromptTemplate(
    template='Write a 5 line summary on the following text.\n{text}',
    input_variables=['text']
)

llm = NakliLLM()
parser = NakliStrOutputParser()

chain = RunnableConnector([template1, llm, parser, template2, llm, parser])

result = chain.invoke({'topic': 'black hole'})
print('\nFinal:', result)