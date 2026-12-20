from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv();

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class Review(TypedDict):  
    key_themes: Annotated[list[str],"xyz"]  # a list will be returned
    summary: Annotated[str,"A brief summary"]
    sentiment: Annotated[str,"return sentiment either +ve, -ve or neutral"]
    pros: Annotated[Optional[list[str]],"xwojo"]
    # we want positive to be pos and neg
    sentiment2:Annotated[Literal["pos","neg"],"return this"]

structured_model = model.with_structured_output(Review) 

result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands. Hoping for a software update to fix this.""")

print(result)  
print(result['summary'])