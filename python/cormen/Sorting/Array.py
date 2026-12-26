import numpy as np

class Array(np.ndarray):
    def __new__(cls, *args, **kwargs):
        return np.asarray(*args, **kwargs).view(cls)

    def __max_crossing_subarray(self, low, middle, high):

        max_left = middle - np.argmax(np.cumsum(self[low:middle][::-1]))-1  # np.argmax(subarray[middle - 1::-1] < 0)
        max_right = middle + np.argmax(np.cumsum(self[middle:high]))+1  # < 0)

        return (max_left, max_right, float(np.sum(self[max_left:max_right])))

    def _maximum_subarray(self, low, high):
        if high == low + 1:
            return (low, high, float(self[low]))

        middle = np.floor((low + high)/2).astype(int)
        (left_low, left_high, left_sum) = self._maximum_subarray(low, middle)
        (right_low, right_high, right_sum) = self._maximum_subarray(middle, high)
        (cross_low, cross_high, cross_sum) = self.__max_crossing_subarray(low, middle, high)

        if left_sum >= right_sum and left_sum >= cross_sum:
            return (left_low, left_high, left_sum)
        elif right_sum >= cross_sum:
            return (right_low, right_high, right_sum)
        else:
            return (cross_low, cross_high, cross_sum)

    def maximum_subarray(self, low=0, high=None):
        if low < 0:
            low = 0

        if high is None or high > self.shape[0]:
            high = self.shape[0]

        return self._maximum_subarray(low, high)


if __name__ == '__main__':
    a = Array([ 12,  -3, -25,  20,  -3, -16, -23,  18,  20,  -7,  12,  -5, -22,
        15,  -4,   7])

    # low, high, sum = a.maximum_subarray()
    # print(a.ary[low:high])

    a.maximum_subarray()