# splitter is in experimental stage

from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# cosine similarity kitna low...decided by standard deviation
# which differnces are big enough to split it 

# Embed each combined group.
# Calculate distance = 1 - cosine similarity for each adjacent pair.
# Work out a threshold from all the distances.
# Split wherever a distance is above the threshold. That spot is a breakpoint.

splitter = SemanticChunker(
    embeddings,  #The model that turns text into vectors
    breakpoint_threshold_type="percentile",  # or std deviation
    breakpoint_threshold_amount=80,  # lower value = more chunks
)

text = (
    "Tea is a popular drink. Many people have it in the morning. "
    "Cricket is played with a bat and ball. Each team has eleven players."
)

for chunk in splitter.split_text(text):
    print(chunk)
    print("---")