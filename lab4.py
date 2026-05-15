import time

def factorial_recursive(n):
    """
    Обчислює факторіал рекурсивним методом.
    """
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def factorial_iterative(n):
    """
    Обчислює факторіал ітеративним методом (за допомогою циклу).
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def main():
    print("=" * 50)
    print(" ПРОГРАМА ДЛЯ ОБЧИСЛЕННЯ ФАКТОРІАЛА ЧИСЛА ")
    print("=" * 50)
    
    # Встановлюємо безпечний ліміт для рекурсії, щоб уникнути RecursionError
    RECURSION_LIMIT = 900 

    while True:
        print("\nОпції:")
        print("1 - Обчислити факторіал числа")
        print("2 - Вийти з програми")
        
        choice = input("---> Ваш вибір: ")
        
        if choice == '2':
            print("Роботу програми завершено.")
            break
        elif choice == '1':
            user_input = input("Введіть невід'ємне ціле число: ")
            
            try:
                number = int(user_input)
                
                if number < 0:
                    print("Помилка: факторіал визначений лише для невід'ємних чисел!")
                    continue
                if number > RECURSION_LIMIT:
                    print(f"Помилка: число занадто велике. Введіть число до {RECURSION_LIMIT}, щоб уникнути переповнення стека.")
                    continue
                
                # --- Додатковий функціонал: порівняння швидкодії ---
                
                # Вимірюємо час для рекурсивного методу
                start_time = time.perf_counter()
                res_recursive = factorial_recursive(number)
                time_recursive = time.perf_counter() - start_time
                
                # Вимірюємо час для ітеративного методу
                start_time = time.perf_counter()
                res_iterative = factorial_iterative(number)
                time_iterative = time.perf_counter() - start_time
                
                print(f"\nФакторіал числа {number}: {res_iterative}")
                
                print("\n--- Профілювання продуктивності ---")
                print(f"Час виконання (ітерація): {time_iterative:.7f} секунд")
                print(f"Час виконання (рекурсія): {time_recursive:.7f} секунд")
                
            except ValueError:
                print("Помилка: введено некоректні дані. Будь ласка, введіть ціле число.")
        else:
            print("Помилка: оберіть існуючий пункт меню.")

if __name__ == "__main__":
    main()