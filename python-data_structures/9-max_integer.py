#!/usr/bin/python3
def max_integer(my_list=[]):
    if len(my_list) == 0:
        max_value = None
        return max_value
    else:
        a = my_list.sort()
        max_value = my_list[-1]
        return max_value
