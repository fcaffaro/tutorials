# Given a vector of integers  V = [ 3, 1, 8, 2, 5 ]
# the longest increasing subsequence LIS is
# LIS(V) = [1, 2, 5]

import numpy as np

def lis_length(A):
    ''' Compute the length of the lis in the sequence A'''

    # initialize all lengths to 1
    L = [1] * len(A)

    # works left-to-right
    for i in range(len(L)):
        # Consider only elements on the left and that are minor than of the current one
        subproblems = [L[k] for k in range(i) if A[k] < A[i]]

        # The length of the current seq is the max of the lengths with a connection
        # to the current element + 1
        L[i] = 1 + max(subproblems, default=0)

    return max(L, default=0)


def lis(A):
    L = [1] * len(A)
    prev = [-1] * len(A)

    for i in range(len(L)):
        # Consider only elements on the left and that are minor than of the current one
        subproblems = [(L[k], k) for k in range(i) if A[k] < A[i]]

        # The length of the current seq is the max of the lengths with a connection
        # to the current element + 1
        val, j = max(subproblems, default=(0, -1))

        L[i] = 1 + val
        prev[i] = j

    ind = np.argmax(L)
    res = []
    while ind >= 0:
        res.append(A[ind])
        ind = prev[ind]


    return res[::-1]

if __name__ == '__main__':
    x = lis([3,5,15,1,17,18, 13, 14])