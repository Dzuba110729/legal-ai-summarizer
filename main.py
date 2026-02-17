from file_reader import get_files_data
from llm_client import call_vision_llm

def main():
    from config import FOLDER_PATH
    
    # Считываем файлы
    files_data = get_files_data(FOLDER_PATH)
    
    if not files_data:
        print("Файлы не найдены. Положите картинки (.jpg, .png) или PDF в папку docs.")
        return

    # Получаем саммари
    summary = call_vision_llm(files_data)
    
    if summary:
        print("\n" + "="*30)
        print("САММАРИ ОТ НЕЙРОСЕТИ:")
        print("="*30)
        print(summary)
        
        # Сохраняем в файл
        with open("summary_result.txt", "w", encoding="utf-8") as f:
            f.write(summary)
        print("\nРезультат сохранен в summary_result.txt")
    else:
        print("Не удалось получить ответ от нейросети.")

if __name__ == "__main__":
    main()