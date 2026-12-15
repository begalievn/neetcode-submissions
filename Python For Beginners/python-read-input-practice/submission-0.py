def add_two_numbers() -> int:
    input_str = input()
    str_list = input_str.split(",")
    int_list = []
    for char in str_list:
        int_list.append(int(char))

    return sum(int_list)



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
