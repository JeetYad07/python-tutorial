from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
load_dotenv()

URL = "http://localhost:6333"

client = OpenAI()
# Vector Embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
    # With the `text-embedding-3` class
    # of models, you can specify the size
    # of the embeddings you want returned.
    # dimensions=1024
)

vector_db=QdrantVectorStore.from_existing_collection(
    url=URL,
    collection_name="learning_rag",
    embedding=embedding_model,
)

def process_query(query:str):

    # Relevant chunks from the vector db
    search_results = vector_db.similarity_search(query=query)

    context = "\n\n\n".join([f"Page Content: {result.page_content}\n Page Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}"
                            for result in search_results])

    SYSTEM_PROMPT = """
        You are a helpfull AI Assistant who answers user query based on available
        context reterived from a pdf along with page_contents and page number.

        You should only answer the user based on the following context and navigate the user
        to open the right page number to know more.

        context:{context}
    """

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":query},

        ]
    )

    print(f"Response: {response.choices[0].message.content}")
    return f"{response.choices[0].message.content}"