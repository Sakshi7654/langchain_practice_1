from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS   # from facebook

docs = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="LangChain makes it simple to create apps using large language models."),
    Document(page_content="With LangChain, building LLM-based applications is straightforward."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional vectors."),
    Document(page_content="Python is a popular programming language."),
]

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = FAISS.from_documents(docs, embedding)

# normal similarity retriever
sim_retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# MMR retriever
mmr_retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "lambda_mult": 0.5}  # 0->1  if  0 then diverse results, 1 plain similarity so 05 is good
)
# fetch_k also...see from notes

# Directly on the vector store (no retriever), the same thing is
# results = vectorstore.max_marginal_relevance_search(query, k=3, fetch_k=10, lambda_mult=0.5)

query = "What is LangChain?"

print("SIMILARITY:")
for d in sim_retriever.invoke(query):
    print("-", d.page_content)

print("\nMMR:")
for d in mmr_retriever.invoke(query):
    print("-", d.page_content)