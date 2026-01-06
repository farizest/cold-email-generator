from src.prompt_builder import build_prompt
from src.llm_client import generate_llm_response

def generate_cold_email(job_description: str) -> str:
    prompt = build_prompt(job_description)
    email_text = generate_llm_response(prompt)
    return email_text

