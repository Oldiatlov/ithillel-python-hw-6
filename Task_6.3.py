def multiply_digits_until_single_fixed():
    print("--- Множення цифр числа (Виправлено виведення) ---")
    
    try:
        number_str = input("Введіть ціле число: ")
        current_number = int(number_str)
        
    except ValueError:
        print("Помилка: Введіть коректне ціле число.")
        return

    while current_number > 9:
        
        print(f"\nОбчислення для числа: {current_number}")
        
        product = 1
        current_number_str = str(current_number)
        
        digits_for_print = [] 
        
        for digit_char in current_number_str:
            
            digit = int(digit_char)
            product *= digit
            
            digits_for_print.append(digit_char) 
            
        expression = " * ".join(digits_for_print)
        
        print(f" {expression} = {product}")
        
        current_number = product
        
    print("-" * 30)
    print(f"ФІНАЛЬНИЙ РЕЗУЛЬТАТ: {current_number}")

multiply_digits_until_single_fixed()