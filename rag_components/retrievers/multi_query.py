# removes the ambiguity of the user query
# ek query se multiple query generate hoti hai

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from dotenv import load_dotenv
import logging


load_dotenv()

# switch on logging BEFORE the retriever runs
logging.basicConfig()
logging.getLogger(MultiQueryRetriever.__module__).setLevel(logging.INFO)

docs = [
    Document(page_content="Regular walking and exercise keep your heart strong and improve mood."),
    Document(page_content="Sleeping 7 to 8 hours a night improves memory and overall wellbeing."),
    Document(page_content="Drinking enough water helps digestion and keeps skin healthy."),
    Document(page_content="Eating a balanced diet with vegetables and fruits reduces the risk of disease."),
    Document(page_content="Python is a popular programming language used in AI."),
    Document(page_content="The Eiffel Tower is located in Paris, France."),
]

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(docs, embedding)

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

multiquery_retriever = MultiQueryRetriever.from_llm(
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
    llm=llm
)

query = "How can I stay healthy?"

results = multiquery_retriever.invoke(query)

print(len(results))
for r in results:
    print("-", r.page_content)

