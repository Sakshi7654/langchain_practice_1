# uses the natural layout of text 

from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "Tea is hot.\n\nCoffee is strong. Milk is white."

splitter = RecursiveCharacterTextSplitter(
    chunk_size=20,  # first paragraph, then lines then words, then characters
    chunk_overlap=0
)

chunks=splitter.split_text(text)
print(chunks)   # ['Tea is hot.', 'Coffee is strong.', 'Milk is white.']