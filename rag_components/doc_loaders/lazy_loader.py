from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader=DirectoryLoader(
    path='folder',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs=loader.lazy_load()
print(docs) #shows the object, not your documents, for printing, we need to loop
# print(docs[0].metadata)  # this is also not correct

for doc in docs:  # loop over the doc onjects, not the pdfs or files
    print(doc.metadata)
    print(doc.page_content[:100])  # first 100 characters
    print("-----")