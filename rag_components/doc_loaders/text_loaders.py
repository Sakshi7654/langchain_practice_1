from langchain_community.document_loaders import TextLoader

loader=TextLoader('chai.txt', encoding='utf-8')

docs=loader.load()
print(docs)
type(docs) # list , measn hamare document ko chunks me divide kar diya

print(docs[0]) # page content-> actual complete text and metadata

print(docs[0].page_content)
print(docs[0].metadata)

# chain.invoke({'poem':docs[0].page_content})  in this way we can use the loaded document