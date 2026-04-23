from typing import List

def partition_lomuto(arr: List[int], left: int, right: int) -> int:
    i = left - 1
    pivot = arr[right]
    for j in range(left, right+1):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    return i

def partition_hoare(arr: List[int], left: int, right: int) -> int:
    i, j = left, right
    pivot = arr[left]
    while True:

        j -= 1
        while arr[j] > pivot:
            j -= 1
        
        i += 1
        while arr[i] < pivot:
            i += 1
        
        if i >= j:
            return j
        
        arr[i], arr[j] = arr[j], arr[i]

def quicksort_lomuto(arr: List[int], left: int, right: int) -> None:
    if left >= right:
        return
    p: int = partition_lomuto(arr, left, right)
    quicksort_lomuto(arr, left, p-1)
    quicksort_lomuto(arr, p+1, right)

def quicksort_hoare(arr: List[int], left: int, right: int) -> None:
    if left >= right:
        return
    p: int = partition_lomuto(arr, left, right)
    quicksort_lomuto(arr, left, p)
    quicksort_lomuto(arr, p+1, right)



