#!/usr/bin/python3
def print_last_digit(number):
    if number < 0:
        a = number * -1
    else:
        a = number
    last = a % 10
    print("{}".format(last), end="")
    return last
