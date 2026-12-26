import sys
import math
t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    line = [int(x) for x in sys.stdin.readline().strip()]

    cnt = sum(line)

    for x in line[:-1]:
        if x != 0:
            cnt+=1

    print(cnt)