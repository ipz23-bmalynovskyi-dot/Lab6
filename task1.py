import re

def create_input_file(filename):
    content = """Малиновський Борис Сергійович
Borys Malynovskyi
Найпопулярнішими продуктами корпорації є операційні системи Microsoft Windows та єдиний офісний пакет Microsoft Office. Microsoft володіє значними компаніями в інших частинах ринку, як от кабельна телевізійна мережа MSNBC, інтернет-портал MSN і мультимедійна енциклопедія Microsoft Encarta."""
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"--- Файл {filename} створено ---\n")

def custom_sort_key(word):
    
    clean_word = re.sub(r'[^\w\s]', '', word).lower()
    
    if not clean_word:
        return (2, word)
    
    first_char = clean_word[0]
    
    
    if re.match(r'[а-щьюяєіїґ]', first_char):
        return (0, clean_word)
    
    elif re.match(r'[a-z]', first_char):
        return (1, clean_word)
    else:
        return (2, clean_word)

def main():
    filename = "data.txt"
    
   
    create_input_file(filename)
    
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()
            print("Вихідний текст:")
            print(text)
            print("-" * 30)
            
            
            words = text.split()
            
            
            sorted_words = sorted(words, key=custom_sort_key)
            
            print("Відсортований список слів:")
            print(sorted_words)
            
    except FileNotFoundError:
        print("Файл не знайдено.")

if __name__ == "__main__":
    main()