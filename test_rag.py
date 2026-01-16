from dotenv import load_dotenv
import os
from llm.rag import run_rag

load_dotenv()

cv_text = """
Data Scientist with experience in Python, machine learning,
AWS, and basic NLP projects.
"""

job_description = """
We are looking for a Data Scientist with experience in Python,
cloud platforms, and natural language processing.
"""

result = run_rag(cv_text, job_description)

print("\n=== RESULT ===\n")
print(result)
