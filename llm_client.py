import requests
from config import OPENROUTER_API_KEY, MODEL_NAME

def call_vision_llm(files_data):
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost", 
        "X-Title": "Legal Summarizer Test"
    }

    content_payload = []
    
    # Добавляем системную инструкцию
    content_payload.append({
        "type": "text",
        "text": "Ты — помощник юриста. Проанализируй все предоставленные изображения и тексты. Сделай общее саммари (резюме) документов. Выдели ключевые статьи, понятия, суммы, даты и суть правовых норм. Ответ дай на русском языке."
    })

    # Добавляем файлы (картинки и текст из PDF)
    for item in files_data:
        content_payload.append(item)

    data = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": content_payload
            }
        ]
    }

    print("Отправка данных в нейросеть (это может занять пару минут)...")
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        print(f"Ошибка API: {response.status_code}")
        print(response.text)
        return None
        
    return response.json()['choices'][0]['message']['content']