import numpy as np

def __max_crossing_subarray(A, low, middle, high):
    max_left = middle - np.argmax(np.cumsum(A[low:middle][::-1])) - 1  # np.argmax(subarray[middle - 1::-1] < 0)
    max_right = middle + np.argmax(np.cumsum(A[middle:high])) + 1  # < 0)

    return (max_left, max_right, np.sum(A[max_left:max_right]))


def maximum_subarray(A, low=0, high=None):
    if high == None:
        high = len(A)

    if high == low + 1:
        return (low, high, A[low])

    middle = np.floor((low + high) / 2).astype(int)
    (left_low, left_high, left_sum) = maximum_subarray(A, low, middle)
    (right_low, right_high, right_sum) = maximum_subarray(A, middle, high)
    (cross_low, cross_high, cross_sum) = __max_crossing_subarray(A, low, middle, high)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return (left_low, left_high, left_sum)
    elif right_sum >= cross_sum:
        return (right_low, right_high, right_sum)
    else:
        return (cross_low, cross_high, cross_sum)


def matrix_multiply_recursive(A, B):
    n_A, m_A = A.shape
    n_B, m_B = B.shape

    if n_A == 1 or m_B == 1:
        return A * B
    else:
        mid_row_A = np.floor(n_A / 2).astype(int)
        mid_col_A = np.floor(m_A / 2).astype(int)
        mid_row_B = np.floor(n_B / 2).astype(int)
        mid_col_B = np.floor(m_B / 2).astype(int)

        C = np.zeros((n_A, m_B))
        C[:mid_row_A, :mid_col_B] = matrix_multiply_recursive(A[:mid_row_A, :mid_col_A], B[:mid_row_B, :mid_col_B]) + matrix_multiply_recursive(A[:mid_row_A, mid_col_A:], B[mid_row_B:, :mid_col_B])
        C[:mid_row_A, mid_col_B:] = matrix_multiply_recursive(A[:mid_row_A, :mid_col_A], B[:mid_row_B, mid_col_B:]) + matrix_multiply_recursive(A[:mid_row_A, mid_col_A:], B[mid_row_B:, mid_col_B:])
        C[mid_row_A:, :mid_col_B] = matrix_multiply_recursive(A[mid_row_A:, :mid_col_A], B[:mid_row_B, :mid_col_B]) + matrix_multiply_recursive(A[mid_row_A:, mid_col_A:], B[mid_row_B:, :mid_col_B])
        C[mid_row_A:, mid_col_B:] = matrix_multiply_recursive(A[mid_row_A:, :mid_col_A], B[:mid_row_B, mid_col_B:]) + matrix_multiply_recursive(A[mid_row_A:, mid_col_A:], B[mid_row_B:, mid_col_B:])

    return C


def strassen_multiplication(A, B):
    n_A, m_A = A.shape
    n_B, m_B = B.shape

    if n_A == 1 or m_B == 1:
        return A * B
    else:
        mid_row_A = np.floor(n_A / 2).astype(int)
        mid_col_A = np.floor(m_A / 2).astype(int)
        mid_row_B = np.floor(n_B / 2).astype(int)
        mid_col_B = np.floor(m_B / 2).astype(int)

        [(A11, A12), (A21, A22)] = [np.split(x, [mid_col_A], axis=1) for x in np.split(A, [mid_row_A])]
        [(B11, B12), (B21, B22)] = [np.split(x, [mid_col_B], axis=1) for x in np.split(B, [mid_row_B])]

        S1 = B12 - B22
        S2 = A11 + A12
        S3 = A21 + A22
        S4 = B21 - B11
        S5 = A11 + A22
        S6 = B11 + B22
        S7 = A12 - A22
        S8 = B21 + B22
        S9 = A11 - A21
        S10 = B11 + B12

        P1 = strassen_multiplication(A11, S1)
        P2 = strassen_multiplication(S2, B22)
        P3 = strassen_multiplication(S3, B11)
        P4 = strassen_multiplication(A22, S4)
        P5 = strassen_multiplication(S5, S6)
        P6 = strassen_multiplication(S7, S8)
        P7 = strassen_multiplication(S9, S10)

        C = np.zeros((n_A, m_B))
        C[:mid_row_A, :mid_col_B] = P5 + P4 - P2 + P6
        C[:mid_row_A, mid_col_B:] = P1 + P2
        C[mid_row_A:, :mid_col_B] = P3 + P4
        C[mid_row_A:, mid_col_B:] = P5 + P1 - P3 - P7

        return C


def permute_by_sorting(A):
    ''' nlogn since need to sort random array'''
    n = A.shape[0]
    P = np.random.rand(n)
    return A[np.argsort(P)]

def randomize_in_place(A):
    ''' O(n) since it perfor'''
    n = A.shape[0]
    for i in range(n):
        x =np.random.randint(i,n)
        A[i], A[x] = A[x], A[i]
    return A

def random_search(A, k):
    ''' Search elemnt k in the unsorted array A'''
    n = len(A)
    P = list(range(n))

    while n > 0:
        i = np.random.randint(0, n)
        idx = P.pop(i)
        if A[idx] == k:
            return idx
        n -= 1
    return -1

if __name__ == '__main__':
    a = np.array([ 12,  -3, -25,  20,  -3, -16, -23,  18,  20,  -7,  12,  -5, -22,
        15,  -4,   7])

    print(maximum_subarray(a))
    A= np.array([[1,2], [3,4]])
    B = np.array([[-1, 1], [2, 3]])
    print(strassen_multiplication(A, B))
    random_search(a, -6)