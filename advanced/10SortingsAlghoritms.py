

# Встроенные методы: sorted() и .sort()
#📌 sorted(iterable, key=None, reverse=False) – функция для сортировки любого итерируемого объекта.
#📌 .sort(key=None, reverse=False) – метод списка, сортирует на месте (меняет сам список).
students = [{"name": "Alice", "age": 25}, {"name": "Bob", "age": 20}, {"name": "Dean", "age": 31}]



res = sorted(students, key=lambda x: len(x['name']), reverse=True)

# print(res)


# Классические алгоритмы сортировки


#1) Сортировка пузырьком (Bubble Sort)
#🔹 Идея: идём по массиву и меняем местами соседние элементы, если они в неправильном порядке.

#❌ Медленный (O(n²)), но простой.

def bubble_sort(arr):
    n=len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

print(bubble_sort([4,-5,0,11,2]))


#2) Сортировка выбором (Selection Sort)
#🔹 Идея: ищем минимальный элемент и ставим его на место первого, затем второй минимальный – на второе место и т. д.

#❌ Медленный (O(n²)), но делает меньше перестановок, чем пузырьковая.


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:  # Находим минимальный элемент
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]  # Меняем местами
    return arr

print(selection_sort([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]



#3) Сортировка вставками (Insertion Sort)
#🔹 Идея: берём элемент и вставляем его в правильное место в уже отсортированной части массива.

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:  # Двигаем элементы вправо
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key  # Вставляем элемент
    return arr

print(insertion_sort([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]


#4) Быстрая сортировка (Quick Sort)
#🔹 Идея: выбираем опорный элемент (pivot), делим массив на меньшие и большие, сортируем рекурсивно.

#✅ Быстро (O(n log n)), но может быть O(n²) в худшем случае.


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]  # Опорный элемент
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

print(quick_sort([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]


# 5) Сортировка слиянием (Merge Sort)
#🔹 Идея: делим массив пополам, сортируем обе половины, сливаем их в один отсортированный массив.

#✅ Всегда O(n log n), но требует доп. памяти.


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Слияние двух отсортированных массивов
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

print(merge_sort([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]