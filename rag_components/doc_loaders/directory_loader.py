from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from pathlib import Path

# this method also if parent ke parent me doc_loaders hai

docs_dir = Path(__file__).resolve().parent.parent / "doc_loaders"

loader = DirectoryLoader(
    str(docs_dir),     # or path="../doc loaders",
    glob="*.pdf",           
    loader_cls=PyPDFLoader, 
)

# method2

loader=DirectoryLoader(
    path='folder',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs=loader.load()
print(len(docs))

# taking time to run and  sab ek sath memory me load ho rha hai