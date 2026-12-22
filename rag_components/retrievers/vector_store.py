from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]


vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_collection"
)

# Convert vectorstore into a retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

results = retriever.invoke("What is Chroma?")
for r in results:
    print(f"\n---Result---")
    print(r.page_content)



# but in chroma we have direct similairy_search function to search so wy this

# main benefit of this .as_retriever is that it is runnable and can be integrate into a chain
# also using retriever we can have different search strategies
# also-> One interface for any source. A retriever only promises "give me documents for this question". Behind it can be a vector store, Wikipedia, a keyword search, an API or a database. Your chain doesn't change when you swap the source. A vector store has its own methods, which differ between Chroma, FAISS and Pinecone.