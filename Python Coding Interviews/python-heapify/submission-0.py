import heapq
from typing import List


def heapify_strings(strings: List[str]) -> List[str]:
    arr_str = heapq.heapify(strings)

    return arr_str


def heapify_integers(integers: List[int]) -> List[int]:
    arr_int = heapq.heapify(integers)

    return arr_int


def heap_sort(nums: List[int]) -> List[int]:
    heapq.heapify(nums)
    sorted_nums = []
    while nums:
        sorted_nums.append(heapq.heappop(nums))

    return sorted_nums


# do not modify below this line
print(heapify_strings(["b", "a", "e", "c", "d"]))
print(heapify_integers([3, 4, 5, 1, 2, 6]))
print(heap_sort([3, 4, 5, 1, 2, 6]))
