"""Дана последовательность целых чисел и число K . Ваша задача — найти максимальное произведение любой подпоследовательности из K  элементов этой последовательности.
"""
N = int(input())
arr = list(map(int, input().split()))
k = int(input())

def max_product_subarray(arr, k):
    max_product = None

    for i in range(len(arr) - k + 1):
        product = 1
        for j in range(i, i + k):
            product *= arr[j]

        if max_product is None or product > max_product:
            max_product = product

    return max_product


print(max_product_subarray(arr, k))
# def calc_max_mult(arr):
#     max_mult = 0
#     for i in range(len(arr) - 1):
#         a = arr[i] * arr[i + 1]
#         if a > max_mult:
#             max_mult = a
#     return max_mult


# print(calc_max_mult(arr))
