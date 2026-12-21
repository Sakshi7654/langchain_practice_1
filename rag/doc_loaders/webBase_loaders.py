from langchain_community.document_loaders import WebBaseLoader

loader=WebBaseLoader('https://medium.com/blog')

docs=loader.load()

print(len(docs))  # only 1 document
print(docs[0].page_content)