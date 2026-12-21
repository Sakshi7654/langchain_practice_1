from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what's possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.
"""
loader = DirectoryLoader(
    path="../doc_loaders/folder",   # up one level, then into "doc loaders"
    glob="*.pdf",
    loader_cls=PyPDFLoader,
)
docs = loader.load()
print(docs[0].metadata["source"])   # e.g. ../doc loaders/sample.pdf
print(docs[0].metadata["page"])     # e.g. 0 (the first page)

splitter = CharacterTextSplitter(
    chunk_size=100,    
    chunk_overlap=0,     # no. of chunks will increase
    separator=''         # It splits the text at every separator, then joins the pieces back together until adding one more would exceed chunk_size
)

# chunks = splitter.split_text(text)
result= splitter.split_documents(docs) # for document

# print(len(chunks))
print(result[0])