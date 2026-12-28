from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from qdrant_client.http.models import Distance, VectorParams
from langchain_qdrant import QdrantVectorStore

load_dotenv()

URL = "http://localhost:6333"
pdf_path = Path(__file__).parent / "Martin-Kleppmann---Designing-Data-Intensive-Applications_-O....pdf"



# Load this file in python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

# chunking
# split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=10000,
    chunk_overlap=4000 # it help to maintain the context of prev paragraph
)

chunks = text_splitter.split_documents(documents=docs)

# Vector Embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
    # With the `text-embedding-3` class
    # of models, you can specify the size
    # of the embeddings you want returned.
    # dimensions=1024
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url = URL,
    collection_name="learning_rag"

)
print("Indexing of Documents done.")

# print(docs[39])