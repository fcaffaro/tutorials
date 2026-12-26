import sys
import math
import numpy as np
import operator
from numbers import Number
from typing import Sequence

def resize(x, k):
    x.resize(k)


class Heap(np.ndarray):

    def __new__(cls, input_array, dtype=np.int32, preallocate=None, priority='max', key_extractor=lambda x: x, **kwargs):
        obj = super(Heap, cls).__new__(cls, preallocate or len(input_array), dtype=object, **kwargs)
        # obj = np.array(input_array, dtype=type(input_array[0])).view(cls)
        # return np.ndarray.__new__(cls, input_array, dtype=dtype, **kwargs).view(cls)
        return obj


    def __array_finalize__(self, obj):
        if obj is None: return
        self.heap_size = getattr(obj, 'heap_size', len(obj))


    def __init__(self, input_array, priority='max', key_extractor=lambda x: x, **kwargs):
        '''
        Return a new array of given shape and type, filled with ones.

        Parameters
        ----------
        input_array : int or sequence of ints
            Shape of the new array, e.g., ``(2, 3)`` or ``2``.
        priority : str
            Defines the priority method of the heap: 'max'
            The desired data-type for the array, e.g., `numpy.int8`.  Default is
            `numpy.float64`.
        order : {'C', 'F'}, optional, default: C
            Whether to store multi-dimensional data in row-major (C-style) or column-major (Fortran-style) order in
            memory.

        Returns
        -------
        out : ndarray
            Array of ones with the given shape, dtype, and order.
        '''


        if priority == 'max':
            self.cmp_func = operator.gt
        elif priority == 'min':
            self.cmp_func = operator.lt
        else:
            self.cmp_func = priority

        self.key_extractor = key_extractor
        self.heap_size = len(input_array)
        self.__build_heap(input_array)

        
    def __build_heap(self, input_array):
        for i in range(len(input_array)):
            self[i] = input_array[i]

        for i in range((self.heap_size - 1) >> 1, -1, -1):
            self.heapify(i)

    def __str__(self):
        return super(Heap, self[:self.heap_size]).__str__()

    def __repr__(self):
        return super(Heap, self[:self.heap_size]).__repr__()

    def __setitem__(self, key, value):
        if sys._getframe(1).f_code.co_name in ('__init__', '__new__', '__build_heap'):
            super(Heap, self).__setitem__(key, value)
            return

        if key >= self.heap_size:
            raise IndexError(f"the heap has only {self.heap_size} elements")
        else:
            super(Heap, self).__setitem__(key, value)
            if sys._getframe(1).f_code.co_name == 'heapify':
                pass
            else:
                self.heapify(key)

            # for i in range(self.heap_size >> 1, -1, -1):
            #     self.heapify(i)

    def __getitem__(self, item):
        if type(item) is int and item >= self.heap_size:
            raise IndexError(f"the heap has only {self.heap_size} elements")

        return super().__getitem__(item)

    def __parent(self, i):
        return (i - 1) >> 1   # math.floor(i/2)

    def __left(self, i):
        return (i << 1) + 1   # 2 * i

    def __right(self, i):
        return (i<<1) + 2   # 2 * i + 1

    def __len__(self):
        return self.heap_size

    def __array__(self, dtype=None):
        return self[:self.heap_size]

    def heapify(self, i, heap_size=None):

        if heap_size is None or type(heap_size) is not int:
            heap_size = self.heap_size

        l = self.__left(i)
        r = self.__right(i)


        if l < heap_size and self.cmp_func(self.key_extractor(self[l]), self.key_extractor(self[i])):
            if r < heap_size and self.cmp_func(self.key_extractor(self[r]), self.key_extractor(self[l])):
                largest = r
            else:
                largest = l
        else:
            if r < heap_size and self.cmp_func(self.key_extractor(self[r]), self.key_extractor(self[i])):
                largest = r
            else:
                largest = i


        if largest != i:
            self[i], self[largest] = self[largest], self[i]
            self.heapify(largest, heap_size)


    def get_first(self):
        return self[0]


    def pop_first(self):
        if self.heap_size <= 0:
            raise Exception('heap underflow')
        first = self[0]
        self[0] = self[self.heap_size - 1]
        self.heap_size -= 1
        self.heapify(0)
        return first

    def sort(self):
        copy = Heap(np.array(self.__array__()), priority=self.cmp_func, key_extractor=self.key_extractor)
        sorted_array = np.empty(self.heap_size, dtype=self.dtype)
        for i in range(len(copy) - 1, -1, -1):
            sorted_array[i] = copy.pop_first()
        return sorted_array



if __name__ == '__main__':
    # heap = Heap([2, 8, 14, 4, 7, 1, 16, 9, 10, 3], priority='max')
    func = lambda x, y: len(x) > len(y)
    heap = Heap(['a', 'asddasd', 'csa', 'e', 'asd', 'ra', 'cadfsa', 'ca', 'cswa', 'csaas'], priority=func)

    print(heap.sort())
    # heap[0] = 1
