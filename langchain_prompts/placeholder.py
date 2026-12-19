from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


# chat template
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),  #dobara baat hori hai so previous msgs load kardo yaha
    ('human', '{query}')
])

chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'Where is my refund'})
print(prompt)

# for retrieving and storing the chat history