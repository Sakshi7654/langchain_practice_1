from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

code = """
class Calculator:
    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

def greet(name):
    print("Hello", name)
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,  # need to specify the lang
    # language=Language.MARKDOWN 
    chunk_size=100,
    chunk_overlap=0,
)

chunks = splitter.split_text(code)

for i, chunk in enumerate(chunks, 1):
    print(f"--- chunk {i} ---")
    print(chunk)