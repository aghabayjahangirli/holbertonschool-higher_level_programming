#!/usr/bin/python3
import sys
if __name__ == "__main__":
    say = len(sys.argv) - 1
    if say == 0:
        print("0 arguments.")
    elif say == 1:
        print("1 argument:")
    else:
        print("{} arguments:".format(say))
    for i in range(1, say + 1):
        print("{}: {}".format(i, sys.argv[i]))
