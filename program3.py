import json

file_name = "people.json"

try:
    
    with open(file_name, "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    print("Дані, прочитані з файлу:")
    print("-" * 40)
    
    
    for surname, info in loaded_data.items():
        name = info[0]
        patronymic = info[1]
        birth_year = info[2]
        print(f"Прізвище: {surname:15} | Ім'я: {name:10} | По батькові: {patronymic:12} | Рік народження: {birth_year}")

except FileNotFoundError:
    print(f"Файл {file_name} не знайдено. Спочатку запустіть program2.py.")