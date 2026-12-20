from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated

load_dotenv();

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# behind the scene a prompt is generating !!


# shape of the answer we want

# class Review(TypedDict):  
#     summary: str
#     sentiment: str

# annotations, jab may be ek word for example sentiments se llm ko samjh aa jaye ki kya karna hai

class Review(TypedDict):  
    summary: Annotated[str,"A brief summary"]
    sentiment: Annotated[str,"return sentiment either +ve, -ve or neutral"]

structured_model = model.with_structured_output(Review)  # wraps our model so that the response is alwasys like 

result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands. Hoping for a software update to fix this.""")
# triple quotes """ let you write a long, multi-line string

print(result)  # its type is dictionary
print(result['summary']); # pass summary in string!!
