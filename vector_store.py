from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS

from chunker import chunker

def main():
    chunks = chunker()
    store = FAISS.from_documents(chunks, FastEmbedEmbeddings())
    return store

if __name__ == "__main__":
    print(main())