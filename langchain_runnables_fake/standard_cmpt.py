# now we need to make sure that all components have std method invoke through abstraction, a abstract calss runnable and all will inherit from it

import random
from abc import ABC , abstractmethod # abstract base class

# ABC is a class you inherit from to mark your class as an abstract base class, a blueprint that isn't meant to be used directly.
# @abstractmethod marks a method that every child class must write itself.


class Runnable(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass

class NakliLLM(Runnable): # now in this we have to declare the invoke method

    def __init__(self):
        print('LLM created')

    def predict(self, prompt):
        response_list = [
            'Delhi is the capital of India',
            'IPL is a cricket league',
            'AI stands for Artificial Intelligence'
        ]
        return {'response': random.choice(response_list)}

    def invoke(self, input):
        return 'sxyz'

class NakliPromptTemplate(Runnable):

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables   # the screenshot cuts off at "inp"

    def format(self, input_dict):
        return self.template.format(**input_dict)

    def invoke(self,input_dict):
        return self.template.format(**input_dict)

class RunnableConnector(Runnable):

    def __init__(self, runnable_list):   # runnable list means we pass llm and prompt
        self.runnable_list=runnable_list

    def invoke(self, input_data)    :
        for runnable in self,self.runnable_list:
            input_data = runnable.invoke(input_data) ## smartly passing output of one into other input


template=NakliPromptTemplate(

)
llm=NakliLLM(

)

chain=RunnableConnector([template,llm])
chain. invoke({})


# parser
class NakliStrOutputParser(Runnable):
    pass # add what u want