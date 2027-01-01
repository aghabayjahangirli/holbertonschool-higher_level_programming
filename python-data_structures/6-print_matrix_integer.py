#!/usr/bin/python3
def print_matrix_integer(matrix=[[]]):
    for row in matrix:
        line = ""
        for a in row:
            line += "{:d} ".format(a)
        print(line.strip())
