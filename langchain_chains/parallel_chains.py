from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel  # we can parallely exceute multiple chains

load_dotenv()

model1 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
model2 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt1=PromptTemplate(
    template='Generate short notes on {topic}',
    input_variables=['topics']
)
prompt2=PromptTemplate(
    template='Generate 5 short ques answers on {topic}',
    input_variables=['topics']
)
prompt3=PromptTemplate(
    template='Merge the notes and quiz into single documnent \n notes->{notes} and quiz->{quiz}'
)

parser=StrOutputParser()

# parallel chains...part1

parallel_chains= RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz' : prompt2 | model2 | parser
})

# second part

merge_chain = prompt3 | model1 | parser

# connect both parts

chain=parallel_chains | merge_chain

text= """

Honeybees are among the most important insects on Earth. A single colony can hold up to 50,000 bees, all working together with a clear division of labour. The queen's only job is to lay eggs, sometimes more than a thousand in a day. Worker bees, which are all female, clean the hive, feed the young, build wax comb, guard the entrance and collect nectar and pollen. Male bees, called drones, exist mainly to mate with a queen.

When a worker finds a good source of flowers, she returns to the hive and performs a "waggle dance". The angle of the dance shows the direction of the food relative to the sun, and the length of the waggle shows how far away it is. This is one of the few known examples of symbolic communication in animals.

Bees turn nectar into honey by passing it between them and fanning it with their wings until most of the water evaporates. Honey is stored in wax cells and serves as food for the winter. Beyond honey, bees pollinate a large share of the fruits, nuts and vegetables people eat. Because of habitat loss, pesticides and disease, bee populations have declined in many regions, which is why protecting them matters for farming and for nature.

"""

result = chain.invoke({'topic':text})

# print(result)
chain.get_graph().print_ascii()