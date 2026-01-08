"""Дан неотсортированный массив целых чисел. Ваша задача — отсортировать массив по возрастанию, используя любой алгоритм сортировки.
"""
# сортировка выбором
N = int(input())
arr = list(map(int, input().split()))
def sort_mas(N, arr):
    for i in range(N-1):
        min = arr[i]
        min_index = i

        for j in range(i+1, N):
            if arr[j] < min:
                min = arr[j]
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

res = sort_mas(N, arr)
print(*res)

# сортировка пузырьком
N = int(input())
arr = list(map(int, input().split()))
def sort_arr(N, arr):
    for i in range(N-1):
        for j in range(N-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
print(sort_arr(N, arr))
