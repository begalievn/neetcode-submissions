def get_substring(input_string: str, start: int, end: int) -> str:
    length = len(input_string)
    
    if start < 0 or start >= length or end < 0 or end >= length:
        return ""

    return input_string[start:end]



# do not modify below this line
print(get_substring("NeetCode", 1, 7))
print(get_substring("NeetCode", 1, 8))
print(get_substring("NeetCode", 1, 9))
print(get_substring("NeetCode", 0, 2))
print(get_substring("NeetCode", 0, 7))
print(get_substring("NeetCode", 4, 8))
