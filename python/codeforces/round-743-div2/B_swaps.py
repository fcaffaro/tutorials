import sys
import math
t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    d = {}
    a = []
    b = []

    for i,x in enumerate(sys.stdin.readline().strip().split()):
        x = int(x)
        d[x] = i
        a.append(x)

    for i,x in enumerate(sys.stdin.readline().strip().split()):
        x = int(x)
        d[x] = i
        b.append(x)

    m = 2*n
    for k in a:
        i = d[k]
        for x in range(k+1, 2*n +1, 2):
            j = d[x]
            if j + i < m:
                m = j + i
    #
    # m = 2*n
    # for i,x in enumerate(a):
    #     for j,y in enumerate(b):
    #         if y > x:
    #             if j+i < m:
    #                 m = j+i
    #                 break
    print(m)
