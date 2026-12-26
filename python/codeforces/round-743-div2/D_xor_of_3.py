import sys
import math
t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    a = [int(x) for x in sys.stdin.readline().strip().split()]

    i = n - 3
    flag = True
    cnt = 0
    moves = []
    while flag:
        flag = False
        x = a[i:i+3]
        if sum(x) == 2 or sum(x) == 1:
            cnt += 1
            moves.append(i+1)
            a[i:i+3] = [0, 0, 0]
            flag = True
        i -= 2
        if i < 0:
            i = n - 3

    if sum([k == 0 for k in a]) == len(a):
        print("YES")
        print(cnt)
        if cnt > 0:
            print(" ".join([str(k) for k in moves]))
    else:
        print("NO")