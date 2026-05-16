from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader

def chunker(file = 'data.txt'):
    return CharacterTextSplitter(chunk_size=500).split_documents(TextLoader(file).load())
    
if __name__ == "__main__":
    print(chunker())