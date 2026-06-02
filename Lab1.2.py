def find_subarrays(arr, target):
    """Шукає всі підрядки, сума яких дорівнює цільовому значенню."""
    result = []
    max_len = 0
    
    # Перебираємо всі можливі початкові індекси підрядка
    for i in range(len(arr)):
        current_sum = 0
        # Перебираємо всі кінцеві індекси, починаючи з i
        for j in range(i, len(arr)):
            current_sum += arr[j]
            
            # Якщо сума дорівнює заданому числу A
            if current_sum == target:
                sub_arr = arr[i:j+1]
                result.append(sub_arr)
                
                # Оновлюємо максимальну довжину
                if len(sub_arr) > max_len:
                    max_len = len(sub_arr)
                    
    return result, max_len

def main():
    # Задані значення згідно з умовою
    arr = [2, 3, 7, 2, 1, 0, 5, 2, 3, 1, 8, 4, 8]
    A = 10
    
    print("Вхідні дані:")
    print(", ".join(map(str, arr)))
    print(f"A = {A}\n")
    
    subarrays, max_length = find_subarrays(arr, A)
    
    print("Вихідні дані:")
    for sub in subarrays:
        # Виводимо масив у форматі через кому
        print(", ".join(map(str, sub)))
        
    print(f"Максимальна кількість елементів: {max_length}")

if __name__ == "__main__":
    main()