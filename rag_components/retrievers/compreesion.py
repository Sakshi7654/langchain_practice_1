from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from dotenv import load_dotenv

load_dotenv()

# chunks that mix relevant and irrelevant sentences
docs = [
    Document(page_content=(
        "The Grand Canyon is a famous natural landmark in Arizona. "
        "Millions of tourists visit it every year. "
        "Photosynthesis is the process by which green plants convert sunlight into energy. "
        "The canyon was carved by the Colorado River over millions of years."
    )),
    Document(page_content=(
        "Cricket is very popular in India. "
        "Chlorophyll in leaves absorbs sunlight, which powers photosynthesis. "
        "The IPL is the biggest cricket league in the world."
    )),
    Document(page_content=(
        "Python is a popular programming language. "
        "Plants release oxygen as a by-product of photosynthesis. "
        "Many developers use Python for data science."
    )),
]

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(docs, embedding)

base_retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

compressor = LLMChainExtractor.from_llm(llm)

compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=compressor
)

query = "What is photosynthesis?"

print("BEFORE (normal retriever):")
for d in base_retriever.invoke(query):
    print("-", d.page_content, "\n")

print("AFTER (compressed):")
for d in compression_retriever.invoke(query):
    print("-", d.page_content, "\n")