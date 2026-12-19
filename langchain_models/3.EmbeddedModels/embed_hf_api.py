from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()  

embedding = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

result = embedding.embed_query("hello")
print(str(result))
print(len(result))   # 384 numbers


#using apis is not recomended because credits reach their limits