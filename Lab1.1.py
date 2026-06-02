def is_prime(n):
    """Перевіряє, чи є число простим."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def main():
    print("--- Пошук простих чисел ---")
    try:
        a = int(input("Введіть число a: "))
        b = int(input("Введіть число b: "))
    except ValueError:
        print("Помилка: потрібно вводити цілі числа!")
        return

    # Визначаємо початок і кінець діапазону, незалежно від того, що більше
    start = min(a, b)
    end = max(a, b)

    print(f"\nПрості числа між {start} та {end}:")
    
    found = False
    for num in range(start, end + 1):
        if is_prime(num):
            print(num, end=" ")
            found = True
            
    if not found:
        print("Простих чисел у цьому діапазоні не знайдено.")
    print()

if __name__ == "__main__":
    main()