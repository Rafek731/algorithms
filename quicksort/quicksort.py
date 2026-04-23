from typing import List
def partition_lomuto(arr: List[int], left: int, right: int) -> List[int]:
    i = left - 1
    pivot = arr[right]
    for j in range(left, right+1):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    return i



