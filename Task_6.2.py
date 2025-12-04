SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE  
SECONDS_PER_DAY = 24 * SECONDS_PER_HOUR  

def format_seconds_to_time():
    """
    Переводить задану кількість секунд у формат днів, годин, хвилин, секунд.
    """
    print("--- Переведення секунд у формат часу ---")
    
    try:
        seconds_input = int(input("Введіть кількість секунд (0 до 8639999): "))
    except ValueError:
        print("Помилка: Введіть коректне ціле число.")
        return

    if not (0 <= seconds_input < 8640000):
        print("Помилка: Число повинно бути >= 0 і < 8640000.")
        return

    remaining_seconds = seconds_input

    days = remaining_seconds // SECONDS_PER_DAY
    
    remaining_seconds %= SECONDS_PER_DAY 

    hours = remaining_seconds // SECONDS_PER_HOUR
    
    remaining_seconds %= SECONDS_PER_HOUR

    minutes = remaining_seconds // SECONDS_PER_MINUTE
    
    seconds = remaining_seconds % SECONDS_PER_MINUTE 

    formatted_hours = str(hours).zfill(2)
    formatted_minutes = str(minutes).zfill(2)
    formatted_seconds = str(seconds).zfill(2)
    
    if days == 1:
        day_word = "день"
    else:
        day_word = "днів"
        
    output = (f"{days} {day_word}, "
              f"{formatted_hours}:{formatted_minutes}:{formatted_seconds}")

    print(f"\nВведені секунди: {seconds_input}")
    print(f"Формат часу: {output}")

format_seconds_to_time()