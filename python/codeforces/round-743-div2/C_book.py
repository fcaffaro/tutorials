import sys
import math
t = int(sys.stdin.readline())

def check_req(i, r_list):
    for r in r_list[i]:
        if r > i:
            return 1 + check_req(r-1, r_list)


    return 0

for _ in range(t):
    n = int(sys.stdin.readline())

    req = []
    for _ in range(n):
        a = [int(x) for x in sys.stdin.readline().strip().split()]
        req.append(set(a[1:]))

    m = -1
    for i in range(len(req)):
        c = check_req(i, req)
        if c > m:
            m = c

    print(m + 1)
    # learned = set()
    # old_len = 0
    # cnt = 0
    # flag = True
    # while flag:
    #     cnt += 1
    #     for c, r in enumerate(req):
    #         if len(r) == 0:
    #             learned.add(c+1)
    #             req[c] = set()
    #         elif len(r.difference(learned)) == 0:
    #             learned.add(c+1)
    #             req[c] = set()
    #
    #     # if sum([len(r)==0 for r in req]) == len(req):
    #     #     print(cnt)
    #     #     break
    #
    #     if len(learned) == len(req):
    #         print(cnt)
    #         flag = False
    #
    #     if old_len == len(learned):
    #         print(-1)
    #         flag = False
