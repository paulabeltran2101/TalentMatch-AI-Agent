from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

def run_rag(cv_text: str, job_description: str):
    # Saltamos el splitter y el vectorstore para evitar el error 429 de embeddings
    
    # 1. Cargar el prompt
    with open("prompts/base_prompt.txt", "r", encoding="utf-8") as f:
        prompt_template = f.read()

    prompt = PromptTemplate(
        input_variables=["context", "cv", "job"],
        template=prompt_template
    )

    # 2. Configurar Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature=0
    )

    # 3. Ejecutar pasándole el CV completo como contexto
    chain = prompt | llm
    
    try:
        response = chain.invoke({
            "context": "CV completo proporcionado abajo.",
            "cv": cv_text,
            "job": job_description
        })
        return response.content
    except Exception as e:
        return f"Error al invocar el modelo: {e}"