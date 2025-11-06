import time

with open(r'e:\Users\admin\Desktop\py\перестановки\generation.txt', 'r') as f:
    data = f.read().split()
    arr = list(map(int, data))

def insertion_sort(arr):
    swaps = 0
    for i in range(len(arr)):
        cursor = arr[i]
        pos = i

        while pos > 0 and arr[pos - 1] > cursor:
            arr[pos] = arr[pos - 1]
            pos = pos - 1
        arr[pos] = cursor
        swaps += 1
    return arr, swaps

start_time = time.time()
sorted_arr, swaps_insertion = insertion_sort(arr.copy())
end_time = time.time()
insert_sort_time = end_time - start_time

with open('sort5.txt', 'w') as f:
    f.write("Сортировка вставкой:\n")
    f.write(' '.join(map(str, sorted_arr)) + '\n')
    f.write(f"Перестановки: {swaps_insertion}\n")
    f.write(f"Время: {insert_sort_time:.4f} секунд\n")
