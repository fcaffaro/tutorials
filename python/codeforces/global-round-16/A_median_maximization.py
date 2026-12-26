import sys
import math
t = int(sys.stdin.readline())

for line in sys.stdin:
    (n,s) = [int(x) for x in line.split(' ')]
    n = int(n//2 +1)
    print(int(math.floor(s/n)))
