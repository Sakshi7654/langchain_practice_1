# as it is output 

# joke generate karaya uski explanation bhi chaiye and jo joke genreate hua hai vo bhi chahiye

# joke generate ho gya ek chain se then two parallel chains from this, one is passthrough and one is another chain that genrates explanation, so passthoruh vali just pass kardega joke ko

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

# simple use case
# returns its input unchanged

passthrough = RunnablePassthrough()
print(passthrough.invoke({'topic': 'AI'}))   # {'topic': 'AI'}
print(passthrough.invoke("hello"))           # hello


model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Explain the following joke \n {text}',
    input_variables=['text']
)

joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),                          # keeps the joke as it is
    'explanation': RunnableSequence(prompt2, model, parser) # explains the joke
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = final_chain.invoke({'topic': 'cricket'})

print(result['joke'])
print(result['explanation'])