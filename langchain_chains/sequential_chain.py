# double calling the llm using previous output
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser=StrOutputParser()


prompt1=PromptTemplate(
    template='Generate report on {topic}',
    input_variables=['topics']
)
prompt2=PromptTemplate(
    template='Generate summary on {topic}',
    input_variables=['topics']
)


chain= prompt1 | model | parser | prompt2 | model | parser

result=chain.invoke({'topic':'cricket'})
print(result)
