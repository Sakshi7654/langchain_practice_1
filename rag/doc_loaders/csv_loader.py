from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path="data.csv", encoding="utf-8")

docs = loader.load()

print(len(docs))                 # number of rows
print(docs[0].page_content)      # first row as text
print(docs[0].metadata)          # file name and row number