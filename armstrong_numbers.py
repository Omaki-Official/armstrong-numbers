def find_armstrong_numbers(n):
    """
    Находит все n-значные числа Армстронска.
    
    Args:
        n (int): количество цифр в числе (1 < n < 10)
    
    Returns:
        list: список чисел Армстронска
    """
    if n <= 0 or n >= 10:
        raise ValueError("n должно быть в диапазоне от 1 до 9")
    
    # Определяем диапазон для n-значных чисел
    start = 10**(n-1)
    end = 10**n - 1
    
    # Предварительно вычисляем степени для цифр 0-9
    powers = [i**n for i in range(10)]
    
    armstrong_numbers = []
    
    # Проверяем каждое число в диапазоне
    for number in range(start, end + 1):
        total = 0
        temp = number
        
        # Суммируем цифры, возведенные в n-ю степень
        while temp > 0:
            digit = temp % 10
            total += powers[digit]
            temp //= 10
        
        # Если сумма равна исходному числу, добавляем в результат
        if total == number:
            armstrong_numbers.append(number)
    
    return armstrong_numbers

def main():
    """Основная функция программы."""
    print("Поиск n-значных чисел Армстронска")
    print("--------------------------------")
    
    try:
        n = int(input("Введите количество цифр n (1-9): "))
        
        if n < 1 or n > 9:
            print("Ошибка: n должно быть в диапазоне от 1 до 9")
            return
        
        print(f"\nПоиск {n}-значных чисел Армстронска...")
        numbers = find_armstrong_numbers(n)
        
        if numbers:
            print(f"Найдено {len(numbers)} чисел:")
            for num in numbers:
                # Форматируем вывод с разложением на степени
                digits = [int(d) for d in str(num)]
                expansion = " + ".join([f"{d}^{n}" for d in digits])
                print(f"{num} = {expansion}")
        else:
            print(f"{n}-значные числа Армстронска не найдены.")
            
    except ValueError:
        print("Ошибка: введите целое число от 1 до 9")

if __name__ == "__main__":
    main()
