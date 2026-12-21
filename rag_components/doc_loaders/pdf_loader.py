# works page by page...if 25 pages, then 25 documnet objects har ek doc obj ka apna metadata and content
from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader('ex_pdf.pdf')
docs= loader.load();
# print(docs[0].page_content)
print(docs[0].metadata)