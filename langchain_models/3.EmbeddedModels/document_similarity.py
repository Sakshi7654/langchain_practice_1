from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

embedding=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

documents = [
    "Delhi is the capital of India and one of the oldest continuously inhabited cities in the world. It is home to landmarks such as the Red Fort, India Gate and Qutub Minar.",
    "Paris is the capital of France and is famous for its art, fashion and cuisine. Millions of tourists visit the Eiffel Tower and the Louvre Museum there every year.",
    "Mumbai is the financial capital of India and the centre of the Hindi film industry. The city is known for its busy local trains, street food and the Gateway of India.",
    "Virat Kohli is one of the most successful batsmen in modern cricket. He has captained the Indian team and broken many records in one day international matches.",
    "Python is a popular programming language known for its simple and readable syntax. It is widely used in web development, data science and artificial intelligence.",
    "Machine learning is a branch of artificial intelligence where computers learn patterns from data instead of being explicitly programmed. It powers recommendation systems and voice assistants.",
]
query='Tell me about virat kohli'

doc_embeddings=embedding.embed_documents(documents)
query_embeddings=embedding.embed_query(query)

score=cosine_similarity([query_embeddings],doc_embeddings)[0] #both values that we are passing must be 2d lists
# print(score)  # answer is a 2d list without [0]
#we want simple list so atlast->[0]

# now we want to sort but then the positions will be lost so add indexings
index,highestScore= sorted(list(enumerate(score)),key=lambda x:x[1])[-1]  # sort on the basis of second ele
# -1 because we want the largest one

print(documents[index])
print("Similarity score is:",highestScore)


# in rag we do store these embeddings

# baar code run hoga har baar embeddings generate hogi...costlier operation