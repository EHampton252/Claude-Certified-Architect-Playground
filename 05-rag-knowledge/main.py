"""
Domain: RAG & Knowledge Retrieval
Practice areas:
  - Generating embeddings with the Voyage API (Anthropic-recommended)
  - Storing and querying a vector store (ChromaDB used here)
  - Building a retrieval pipeline: embed query → search → augment prompt
  - Chunking strategies for documents
  - Re-ranking and filtering retrieved results
"""

import os
from dotenv import load_dotenv
import anthropic
import chromadb

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
chroma_client = chromadb.Client()


def chunk_document(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    # TODO: split text into overlapping chunks of ~chunk_size characters
    return []


def embed_texts(texts: list[str]) -> list[list[float]]:
    # TODO: use an embedding model to convert texts → vectors
    # Note: Claude does not produce embeddings directly; use Voyage AI or another provider.
    # Voyage: https://docs.anthropic.com/en/docs/build-with-claude/embeddings
    return []


def build_index(documents: list[str]) -> chromadb.Collection:
    # TODO: chunk documents, embed chunks, upsert into a ChromaDB collection
    collection = chroma_client.get_or_create_collection("knowledge")
    return collection


def retrieve(collection: chromadb.Collection, query: str, top_k: int = 3) -> list[str]:
    # TODO: embed query, run collection.query(), return top_k text chunks
    return []


def rag_query(collection: chromadb.Collection, question: str) -> str:
    # TODO: retrieve relevant chunks, build an augmented prompt, call Claude
    context_chunks = retrieve(collection, question)
    augmented_prompt = f"Context:\n{chr(10).join(context_chunks)}\n\nQuestion: {question}"
    # TODO: send augmented_prompt to Claude and return the answer
    return augmented_prompt


if __name__ == "__main__":
    sample_docs = [
        "TODO: replace with real documents to index",
    ]
    collection = build_index(sample_docs)
    answer = rag_query(collection, "TODO: replace with a real question")
    print(answer)
