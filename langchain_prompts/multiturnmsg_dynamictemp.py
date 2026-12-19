from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate

#for dynamic template in chatbot type of systems

 # this behaves in slightly different way
# chat_template = ChatPromptTemplate([
#     SystemMessage(content='You are a helpful {domain} expert'),
#     HumanMessage(content='Explain in simple terms, what is {topic}')
# ])  not like this as used in normal prompt ->singleton messages

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])
# this is correct

prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'Dusra'})

print(prompt)