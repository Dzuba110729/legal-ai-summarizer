from llm_client import call_llm

def generate_summary(full_text):
    prompt = f"""
    Ты — помощник юриста. Проанализируй следующий текст и сделай краткое резюме (саммари) всего содержимого.
    Выдели основные темы, понятия, статьи, которые упоминаются.
    Текст:
    {full_text[:15000]} 
    """
    return call_llm(prompt)