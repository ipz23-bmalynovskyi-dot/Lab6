import urllib.parse
import pyperclip

def decode_url(encoded_url):
    decoded_url = urllib.parse.unquote(encoded_url)
    return decoded_url

def main():
    print("--- Програма для декодування URL (Кирилиця) ---")
    
    encoded_input = input("Введіть закодоване посилання: ").strip()
    
    if not encoded_input:
        print("Ви нічого не ввели.")
        return


    result_url = decode_url(encoded_input)
    

    print("\nДекодоване посилання:")
    print(result_url)
    
  
    try:
        pyperclip.copy(result_url)
        print("\n[Успіх]: Посилання скопійовано в буфер обміну!")
    except Exception as e:
        print(f"\n[Помилка]: Не вдалося скопіювати в буфер. Причина: {e}")

if __name__ == "__main__":
    main()