from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

chat_history=[]

while True:
    user_input=input('You: ')
    chat_history.append(user_input)
    if user_input=='exit':
        break
    # result=model.invoke(user_input)   # but now memory is not stored...no context ...so a chat_history list
    result=model.invoke(chat_history) #new input is already appended
    chat_history.append(result.text);
    print("AI: ",result.text)

print(chat_history)

# chat history me we also need to store which msg is of ai and which of user
# 3 types of msgs in langchain-> system, human, ai msgs