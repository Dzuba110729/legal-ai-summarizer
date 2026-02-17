import os
import base64
from pathlib import Path

def encode_image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def get_files_data(folder_path):
    files_data = []
    folder = Path(folder_path)
    
    if not folder.exists():
        print(f"Папка {folder_path} не найдена!")
        return files_data

    print(f"Сканирую папку: {folder_path}...")
    
    for file_path in folder.iterdir():
        if file_path.is_file():
            ext = file_path.suffix.lower()
            
            # Обработка изображений
            if ext in ['.jpg', '.jpeg', '.png', '.webp']:
                print(f"Найдено изображение: {file_path.name}")
                base64_img = encode_image_to_base64(str(file_path))
                files_data.append({
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/{ext.replace('.', '')};base64,{base64_img}"
                    }
                })
            
            elif ext == '.pdf':
                print(f"Найден PDF: {file_path.name}. Пытаюсь извлечь текст...")
                try:
                    from pypdf import PdfReader
                    reader = PdfReader(str(file_path))
                    text_content = ""
                    for page in reader.pages[:5]: # Берем первые 5 страниц для экономии токенов
                        text_content += page.extract_text() + "\n"
                    
                    if text_content.strip():
                        files_data.append({
                            "type": "text",
                            "text": f"Содержимое файла {file_path.name}:\n{text_content}"
                        })
                    else:
                        print(f"Текст в {file_path.name} не извлечен (возможно, это скан). Пропускаем или конвертируем в фото.")
                except ImportError:
                    print("Библиотека pypdf не установлена. Установите: pip install pypdf")
                except Exception as e:
                    print(f"Ошибка чтения PDF {file_path.name}: {e}")

    return files_data