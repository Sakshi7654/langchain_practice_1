from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0 ,max_completion_tokens=10)  # use a current name from AI Studio
result = model.invoke("Suggest me 5 indian male names")
print(result.text)  # reuslt me kafi kuchh hai as it is chat model not llm whose output is just palintext