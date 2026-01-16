from langchain_google_genai import GoogleGenerativeAIEmbeddings # Cambio aquí
from langchain_community.vectorstores import FAISS

#Convertios texto en vectores numéricos
def create_vectorstore(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")

    try:
        vectorstore = FAISS.from_texts(chunks, embeddings)
    except Exception as e:
        if "429" in str(e):
            print("Límite de Google alcanzado. Reintentando en 10 segundos...")
            time.sleep(10)
            vectorstore = FAISS.from_texts(chunks, embeddings)
        else:
            raise e

    return vectorstore

def get_retriever(vectorstore):
    return vectorstore.as_retriever(search_kwargs={"k": 3})