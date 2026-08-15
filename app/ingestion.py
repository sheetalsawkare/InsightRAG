from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.document_loaders.word_document import Docx2txtLoader
from pathlib import Path
from collections import Counter
from chunking import create_chunks
from embed_chunks import generate_chunk_embeddings

md_loader = DirectoryLoader(
    "data",
    glob="**/*.md",
    loader_cls=TextLoader,
    show_progress=True
)

docx_loader = DirectoryLoader(
    "data",
    glob="**/*.docx",
    loader_cls=Docx2txtLoader,
    show_progress=True
)

docx_docs = docx_loader.load()
md_docs = md_loader.load()

documents = md_docs + docx_docs

# Adding metadata

for doc in documents:
    path = Path(doc.metadata["source"])
    doc.metadata["filename"] = path.name
    doc.metadata["department"] = path.parent.name
    doc.metadata["file_type"] = path.suffix

# create chunks
chunks = create_chunks(documents)

# generate embeddings
chunk_records = generate_chunk_embeddings(chunks)
print(f"Chunks: {len(chunks)}")
print(f"Embeddings: {len(chunk_records)}")
print(
    f"Embedding Dimension: {len(chunk_records[0]['embedding'])}"
)

print("\nSample Record:\n")
print(chunk_records[0].keys())
