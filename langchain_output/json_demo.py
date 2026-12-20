from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv();

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

json_schema={
    "title": "Review",
    "type": "object",
    "properties": {
        "key_themes": {
        "type": "array",
        "items": {   # type of each item is string in array
            "type": "string"
        },
        "description": "Write down all the key themes discussed in the review in a list"
        },
        "summary": {
        "type": "string",
        "description": "A brief summary of the review"
        },
        "sentiment": {
        "type": "string",
        "enum": ["pos", "neg"], ###
        "description": "Return sentiment of the review either negative, positive or neutral"
        },
        "pros": {
        "type": ["array", "null"],
        "items": {
            "type": "string"
        },
        "description": "Write down all the pros inside a list"
        },
        "cons": {
        "type": ["array", "null"],
        "items": {
            "type": "string"
        },
        "description": "Write down all the cons inside a list"
        },
        "name": {
        "type": ["string", "null"],
        "description": "Write the name of the reviewer"
        }
    },
    "required": ["key_themes", "summary", "sentiment"]
}

structured_model = model.with_structured_output(json_schema) 

result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands. Hoping for a software update to fix this.""")

print(result)   # result is dictionary only
print(result['summary'])