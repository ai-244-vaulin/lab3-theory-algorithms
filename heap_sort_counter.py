# Лічильники базових операцій
comparisons = 0
assignments = 0


def swap(arr, i, j):
    """Міняє місцями два елементи в масиві."""
    global assignments
    arr[i], arr[j] = arr[j], arr[i]
    assignments += 3  


def sink(arr, i, n):
    """
    Процедура 'занурення' елемента вниз по купі.
    arr: масив
    i: індекс поточного елемента
    n: розмір купи
    """
    global comparisons, assignments

    k = i
    assignments += 1  # k = i
    print(f"Починаємо 'занурювати' елемент: {arr[k]} з індексу {k}")

    while True:
        j = 2 * k + 1  
        assignments += 1

        comparisons += 1
        if j >= n:
            print(f"Елемент {arr[k]} на індексі {k} досяг кінця купи. Завершуємо.")
            break

        if j + 1 < n:
            comparisons += 1
            print(f"Порівнюємо {arr[j]} (лівий) та {arr[j + 1]} (правий). ", end="")
            comparisons += 1
            if arr[j + 1] > arr[j]:
                j += 1
                assignments += 1
                print(f"Обираємо {arr[j]} (правий).")
            else:
                print(f"Обираємо {arr[j]} (лівий).")
        else:
            print(f"Обираємо лівий дочірній елемент: {arr[j]} на індексі {j}")

        comparisons += 1
        if arr[k] >= arr[j]:
            print(f"{arr[k]} (батько) >= {arr[j]} (найбільший дочірній). Елемент на своєму місці.")
            break

        print(f"Міняємо місцями {arr[k]} (батько) та {arr[j]} (дочірній)")
        swap(arr, k, j)
        print(f"Масив після обміну: {arr}")
        k = j
        assignments += 1
        print("---------------------------------")


def heapsort(arr):
    """Алгоритм пірамідального сортування з підрахунком операцій."""
    global comparisons, assignments
    comparisons = 0
    assignments = 0

    n = len(arr)
    assignments += 1
    print(f"Початковий масив: {arr}\n")

    print("--- Фаза 1: Побудова максимальної купи ---")
    for i in range(n // 2 - 1, -1, -1):
        comparisons += 1  
        sink(arr, i, n)

    print(f"\nМасив після побудови купи: {arr}\n")

    print("--- Фаза 2: Сортування ---")
    for i in range(n - 1, 0, -1):
        comparisons += 1
        print(f"Міняємо місцями корінь ({arr[0]}) та останній елемент ({arr[i]})")
        swap(arr, 0, i)
        n -= 1
        assignments += 1
        print(f"Розмір купи зменшився до {n}. Відновлюємо властивості купи.")
        sink(arr, 0, n)
        print(f"Масив на поточному кроці: {arr}\n")

    print(f"Всього порівнянь: {comparisons}")
    print(f"Всього присвоєнь: {assignments}")
    print(f"Загальна кількість базових операцій: {comparisons + assignments}\n")

    return arr


A = [79, 97, 82, 18, 20, 2, 88, 61, 17]
sorted_A = heapsort(A)
print(f"Відсортований масив: {sorted_A}")
