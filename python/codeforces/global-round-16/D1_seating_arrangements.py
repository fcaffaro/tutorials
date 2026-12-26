import sys
import math
t = int(sys.stdin.readline())

for _ in range(t):
    line = sys.stdin.readline().strip()
    (n,m) = [int(x) for x in line.split()]

    a = [int(x) for x in sys.stdin.readline().strip().split()]
    s = 0
    d = {}
    for e in a:
        v = d.get(e, 0)
        s_part = 0

        for k in d.keys():
            if k < e:
                s_part += d.get(k)

        d[e] = v + 1

    t = 0
    r = s_part // m

    s +=

    print(s)
