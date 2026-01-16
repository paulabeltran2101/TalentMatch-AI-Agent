from langchain_text_splitters import RecursiveCharacterTextSplitter

#Realizamos chunking que divide el texto largo en fragmentos solapados para facilitar la búsqueda semántica

def split_text(text: str):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_text(text)
