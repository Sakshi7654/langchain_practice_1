from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id ="TinyLlama/TinyLlama-1.1B-Chat-v1.0",  # hugging face ka konsa model
    task="text-generation" #which task to be performed
)

model=ChatHuggingFace(llm=llm) #llm configure karke bhejna hai

result=model.invoke("Today's stock price")
print(result.content)
