from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document

embedding=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

# document objects
docs = [
    Document(
        page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history.",
        metadata={"team": "Royal Challengers Bangalore"},
    ),
    Document(
        page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles.",
        metadata={"team": "Mumbai Indians"},
    ),
    Document(
        page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles.",
        metadata={"team": "Chennai Super Kings"},
    ),
]

# or
# Separate variables, then grouped into a list
# doc1 = Document(page_content="Virat ...")
# doc2 = Document(page_content="Rohit ...")
# docs = [doc1, doc2]

vector_store = Chroma(
    collection_name="ipl_players",
    embedding_function=embedding,
    persist_directory="chroma_db",
)  # stored in the form of sqlite3


# adding, a unique id is also generated

vector_store.add_documents(docs, ids=["doc1", "doc2", "doc3"])  #Adding ids: this prevents duplicates
# Your database is saved in the chroma_db folder, so it stays there after the script ends.
# Without ids, each run creates new random IDs, so Chroma treats the same text as new

# ids no need to match the actual doc variable name , can be anything

# viewing
vector_store.get(include=['embeddings','documents','metadata']) # include->hame kya kya dekhna hai

#search
results = vector_store.similarity_search(query="Who is a great captain?", k=2)  # k means kitne similar result me chahiye

results = vector_store.similarity_search_with_score("Who is a great captain?", k=2)   # sath me score bhi aaega

# meta-data filtering
vector_store.similarity_search_with_score(
    query="",
    filter={'team': "Chennai Super Kings"}   #metadata se searching
)

# update docs
updated_doc1=Document(
    page_content="asdgilyyt",
    metadat={'hg': 'jsh'}
)
vector_store.update_document(document_id='copy_from..',document=updated_doc1) # second argument is kisse replace karna hai phle vale ko(jiski id bheji hai that needs to be replaced)

#delete docs
vector_store.delete(ids=['71618'])

# for doc in results:
#     print(doc.page_content, doc.metadata)