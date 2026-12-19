from langchain_huggingface import HuggingFaceEmbeddings

embedding=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text="hello"

vector=embedding.embed_query(text)

print(str(vector))

#docs can also be passed