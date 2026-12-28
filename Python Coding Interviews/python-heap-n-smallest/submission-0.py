import heapq
from typing import List


def get_min_element(arr: List[int]) -> int:
    heapq.heapify(arr)

    return heapq.heappop(arr)



def get_min_4_elements(arr: List[int]) -> List[int]:
    heapq.heapify(arr)

    min_4_elements = []

    while len(min_4_elements) <= 4:
        min_4_elements.append(heapq.heappop(arr))

    return min_4_elements

def get_min_2_elements(arr: List[int]) -> List[int]:
    min_2_elements = [0 for _ in range(2)]

    heapq.heapify(arr)

    min_2_elements[1] = heapq.heappop(arr)
    min_2_elements[0] = heapq.heappop(arr)

    return min_2_elements


# do not modify below this line
print(get_min_element([1, 2, 3]))
print(get_min_element([3, 2, 1, 4, 6, 2]))
print(get_min_element([1, 9, 7, 3, 2, 1, 4, 6, 2]))

print(get_min_4_elements([1, 9, 7, 3, 2, 1, 4, 6, 2]))
print(get_min_4_elements([1, 9, 7, 2, 1, 3, 2, 1, 4, 6, 2, 1]))
print(get_min_4_elements([1, 9, 7, 2, 3, 2, 4, 6, 2]))

print(get_min_2_elements([1, 9, 7, 3, 2, 1, 4, 6, 2]))
print(get_min_2_elements([1, 9, 7, 2, 1, 3, 2, 1, 4, 6, 2, 1]))
print(get_min_2_elements([1, 9, 7, 2, 3, 2, 4, 6, 2]))

