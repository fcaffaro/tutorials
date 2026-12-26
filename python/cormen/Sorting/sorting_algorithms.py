import numpy as np
import math
from DataStructures.heap import Heap

def check_input(A, l, r):
    return True


def insertion_sort(A):
    for j in range(1, len(A)):
        key = A[j]
        i = j - 1
        while i >= 0 and A[i] > key:
            A[i+1] = A[i]
            i -= 1
        A[i+1] = key

    return A


def merge(A, p, q, r):
    L = [x for x in A[p:q+1]] + [math.inf]
    R = [x for x in A[q+1:r+1]] + [math.inf]

    i = j = 0
    for k in range(p, r + 1):
        if L[i] <= R[j]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1

def merge_sort(A, p=0, r=None):
    if r == None or r >= len(A):
        r = len(A) - 1
    _merge_sort(A, p, r)

def _merge_sort(A, p, r):
    if p < r:
        q = math.floor((p+r)/2)
        _merge_sort(A, p, q)
        _merge_sort(A, q+1, r)
        merge(A, p, q, r)


def heap_sort(A):
    n = len(A)
    copy = Heap(A)#, priority=self.cmp_func, key_extractor=self.key_extractor)
    sorted_array = np.empty(n)
    for i in range(copy.heap_size - 1, -1, -1):
        sorted_array[i] = copy.pop_first()

    return sorted_array


def quicksort(A, p=0, r=None, key_extractor=lambda x: x, partition_method='classic'):
    if r is None:
        r = len(A) - 1

    if partition_method == 'randomized':
        partition_method = __randomized_partition
    else:
        partition_method = __partition

    if check_input(A, p, r):
        return _quicksort(A, p=p, r=r, partition_method = partition_method, key_extractor=key_extractor)


def _quicksort(A, p, r, partition_method, key_extractor):
    '''
    Quicksort is a sorting algorithm that applies a divide-and-conquer strategy. Considering a subarray A[p:r]:
        - Divide: find q that partition the subarray into L = A[p:q-1] and R = A[q+1:r] such that all the elements
            in L are < than A[q] and all elements in R are > than A[q]
        - Conquer: sort L and R recursively
        - Combine: no work is needed since the subarrays are already sorted
    :param A:
    :param p:
    :param r:
    :return:
    '''
    if p < r:
        q = partition_method(A, p, r, key_extractor)
        _quicksort(A, p, q-1, partition_method, key_extractor)
        _quicksort(A, q+1, r, partition_method, key_extractor)

    return A

def __partition(A, p, r, key_extractor):
    pivot = key_extractor(A[r])
    i = p - 1
    for j in range(p, r):
        if key_extractor(A[j]) <= pivot:
            i+=1
            A[i], A[j] = A[j], A[i]
    A[i+1], A[r] = A[r], A[i +1]
    return i+1

def __randomized_partition(A, p, r, key_extractor):
    i = np.random.randint(p,r+1)
    A[i], A[r] = A[r], A[i]
    return __partition(A, p, r, key_extractor)


def counting_sort(A):
    C = np.zeros(max(A)+1)
    val, count = np.unique(A, return_counts=True)
    C[val] = count
    C = np.cumsum(C).astype(int) - 1
    B = np.empty_like(A)
    for i in range(len(A)):
        B[C[A[i]]] = A[i]
        C[A[i]] -= 1

    return B

def radix_sort(A, d):
    for key_extractor in d:
        A = quicksort(A, key_extractor=key_extractor)

    return A

def bucket_sort(A):
    '''
    Bucket sort assume that the input is drawn from a uniform distribution over the interval [0,1)
    :param A:
    :return:
    '''

    n = len(A)
    B = [[] for _ in range(n)]
    for i in range(n):
        B[math.floor(n*A[i])].append(A[i])

    r = []
    for i,l in enumerate(B):
        if l is not []:
            r += insertion_sort(l)

    return r

if __name__ == '__main__':
    ary = [2, 8, 7, 1, 3, 5, 6, 4]
    # print(insertion_sort(ary))
    ary = quicksort(ary)
    print(ary)

    ary = ['27/12/2020', '04/07/2020', '30/01/2021', '04/02/2021']
    key_extractors = [lambda x: int(x.split('/')[0]), lambda x: int(x.split('/')[1]), lambda x: int(x.split('/')[2])]

    ary = radix_sort(ary, d=key_extractors)
    print(ary)

    ary = np.random.rand(10)
    ary = bucket_sort(ary)
    print(ary)


    import time
    start = time.time()
    for i in range(100):
        ary = np.random.rand(10000)
        quicksort(ary)

    print(f"Time of quicksort 100 arrays of 10000 elements {time.time() - start}s")

    start = time.time()
    for i in range(100):
        ary = np.random.rand(10000)
        bucket_sort(ary)

    print(f"Time of bucketsort 100 arrays of 10000 elements {time.time() - start}s")