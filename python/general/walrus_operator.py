import numpy as np
import re


if __name__ == '__main__':

    f = lambda x: x+2

    if (res := re.match('\w', '12or4')):
        print(res.group(0))

    # with open(...) as f:
    #     while chunk := f.read(512):
    #         process(chunk)

    n = 12
    data = [7, 8,9, 12, 24]
    # Share subexpression in list comprehension
    print([y for k in data if (y := f(k)) > 10])

    # Reuse a value that is expensive to compute
    print([y := f(n), y**2, y**3])