
ukr_alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
eng_alphabet = "abcdefghijklmnopqrstuvwxyz"

def custom_sort_key(word):
    """
    Функція для визначення пріоритету сортування.
    Спочатку українські літери, потім англійські (без урахування регістру).
    """
    word_lower = word.lower()
    sort_key = []
    
    for char in word_lower:
        if char in ukr_alphabet:
            
            sort_key.append((0, ukr_alphabet.index(char)))
        elif char in eng_alphabet:
            
            sort_key.append((1, eng_alphabet.index(char)))
        else:
            
            sort_key.append((2, ord(char)))
            
    return sort_key


words_list = [
    'apple', 'Banana', 'апельсин', 'Банан', 
    'іскра', 'Їжак', 'єнот', 'Європа', 
    'їжа', 'Історія', 'кіт', 'Dog', 'інформація', 'Windows'
]

print("Заданий список:")
print(words_list)
print("-" * 50)


sorted_list = sorted(words_list, key=custom_sort_key)

print("Відсортований список:")
print(sorted_list)