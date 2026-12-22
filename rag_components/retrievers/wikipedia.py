from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(top_k_results=2, lang="en")
docs = retriever.invoke("History of Delhi")  # using invoke function so it is runnable
print(docs[0].page_content[:300])