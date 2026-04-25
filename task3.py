import json

def main():
    students_data = {
        "Малиновський": ["Борис", "Сергійович", 2004],
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Українка": ["Леся", "Петрівна", 1871],
        "Франко": ["Іван", "Якович", 1856],
        "Коцюбинський": ["Михайло", "Михайлович", 1864],
        "Стус": ["Василь", "Семенович", 1938],
        "Ліна": ["Костенко", "Василівна", 1930],
        "Сковорода": ["Григорій", "Савич", 1722],
        "Гончар": ["Олесь", "Терентійович", 1918],
        "Симоненко": ["Василь", "Андрійович", 1935]
    }

    file_name = "data.json"


    try:
        with open(file_name, 'w', encoding='utf-8') as json_file:
            json.dump(students_data, json_file, ensure_ascii=False, indent=4)
        print(f"--- Дані успішно записано у файл {file_name} ---")
    except Exception as e:
        print(f"Помилка при записі: {e}")


    print("\nЧитання даних з файлу:")
    try:
        with open(file_name, 'r', encoding='utf-8') as json_file:
            loaded_data = json.load(json_file)
            
            for surname, info in loaded_data.items():
                first_name = info[0]
                patronymic = info[1]
                birth_year = info[2]
                print(f"Прізвище: {surname:15} | Ім'я: {first_name:10} | По батькові: {patronymic:15} | Рік: {birth_year}")
                
    except FileNotFoundError:
        print("Файл не знайдено.")
    except Exception as e:
        print(f"Помилка при читанні: {e}")

if __name__ == "__main__":
    main()