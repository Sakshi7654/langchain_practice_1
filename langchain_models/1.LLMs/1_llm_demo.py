# langchain understood from here only how to talk with openai api
from langchain_openai import OpenAI  
from dotenv import load_dotenv

load_dotenv()  #api key loaded

#openai ka object, its which model
llm=OpenAI(model='gpt-5.6-terra')

#used to communicate
result=llm.invoke("What is the capital of India") #send the que...model will send us the reply
print(result)  

