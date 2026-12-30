#!/usr/bin/python3
elifba = range(97, 123)
for i in elifba:
    if chr(i) == 'e' or chr(i) == 'q':
        continue
    print("{}".format(chr(i)), end="")
