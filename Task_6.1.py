import string

ALL_LETTERS = string.ascii_letters 

def get_letters_range():
    """
    Приймає дві літери через дефіс і повертає всі символи між ними.
    """
    print("--- Пошук символів у діапазоні ---")
    
    user_input = input("Введіть дві літери через дефіс (наприклад, 'a-c'): ")
    
    try:
        start_char, end_char = user_input.split('-')
    except ValueError:
        print("Помилка: Введіть рівно дві літери, розділені дефісом.")
        return

    try:
        start_index = ALL_LETTERS.index(start_char)
        end_index = ALL_LETTERS.index(end_char)
    except ValueError:
        print("Помилка: Переконайтесь, що введено лише літери.")
        return

    result = ALL_LETTERS[start_index : end_index + 1]

    print(f"\nВхід: '{user_input}'")
    print(f"Результат: {result}")
    
    return result

get_letters_range()