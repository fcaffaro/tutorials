import sys
import math
t = int(sys.stdin.readline())

for line in sys.stdin:
    line = line.strip()
    s = set(line)
    x = 0
    if len(s) == 1:
        x = (int(s.pop()) + 1) % 2
        print(x)

    else:

        i = 0
        n = line[i]
        f = len(line)-1
        n2 = line[f]

        if int(n) == 0:
            while i < len(line) and line[i] == n:
                i += 1
            x += 1
        if int(n2) == 0:
            while f > i and line[f] == n2:
                f -= 1
            x += 1
        if int(n) == 1 and int(n2) == 1:
            while i < len(line) and line[i] == n:
                i += 1

            while f > i and line[f] == n2:
                f -= 1

        s = set(line[i:f+1])

        if len(s) > 1:
            print(2)
        else:
            x += (int(s.pop()) + 1) %2
            print(x)