import sys
import math
t = int(sys.stdin.readline())

for _ in range(t):
    c = int(sys.stdin.readline())
    s = 0
    line1 = [int(x) for x in sys.stdin.readline().strip()]
    line2 = [int(x) for x in sys.stdin.readline().strip()]

    line = [x+y for x,y in zip(line1, line2)]
    ind_2 = [i for i, k in enumerate(line) if k == 2]

    for i,c in enumerate(line):
        if c == 2:
            s += 0
        elif c == 1:
            s += 2
        else:
            skip = False
            if (i-1 >= 0 and line[i-1]==2):
                j = i-1
                if j in ind_2:
                    s +=2
                    ind_2.remove(j)
                    skip = True
            if not skip and (i+1 < len(line) and line[i+1] == 2):
                j = i+1
                if j in ind_2:
                    s +=2
                    ind_2.remove(j)
                    skip = True
            if not skip:
                s += 1
    print(s)