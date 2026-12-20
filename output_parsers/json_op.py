from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = JsonOutputParser()  #parser = JsonOutputParser() Creates the parser. It does two jobs: it writes instructions telling the model to answer in JSON, and it reads the model's reply back into a Python dictionary. The first job is used before the model call, and the second after it.

template = PromptTemplate(
    template='Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

prompt = template.format()  # invoke can also be used

# template.invoke({})  directly can't be send as it needs an input argument so pass {}

result=model.invoke(prompt) # json format

final=parser.parse(result.content)   # parser converts json text to python dictionary
print(final)  #type is dictionary


# or just
# chain = template | model | parser
# result=chain.invoke()