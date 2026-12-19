from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding=OpenAIEmbeddings(model="text-embedding-3-small", dimensions=32)

documents=[
    "Delhi is the capital of the india",
    "Chandigarh is the capital of haryana",
    "I love Singapore"
]
result=embedding.embed_documents(documents)       
print(str(result))