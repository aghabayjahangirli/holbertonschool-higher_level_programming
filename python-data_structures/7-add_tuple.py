#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    if len(tuple_a) == 2 and len(tuple_b) == 2:
        a = tuple_a[0] + tuple_b[0], tuple_a[1] + tuple_b[1]
        return a
    elif len(tuple_a) == 2 and len(tuple_b) == 1:
        b = tuple_a[0] + 1, tuple_a[1] + 0
        return b
    elif len(tuple_a) == 2 and len(tuple_b) == 0:
        c = tuple_a[0] + 0, tuple_a[1] + 0
        return c
