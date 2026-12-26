import sys
import math
import numpy as np
import operator
import pandas as pd
from numbers import Number
from typing import Sequence

class Heap():
    def __init__(self):
        def __init__(self, input_array, priority='max', key_extractor=lambda x: x, **kwargs):
            '''
            Construct a heap starting from an array of objects.

            Parameters
            ----------
            input_array : sequence of objects
            priority : str or function
                Defines the priority method or the function used to compare the elements. Priority can be:
                    - 'max': the root of the heap is the max value (in natural order)
                    - 'min': the root of the heap is the min value (in natural order)
                    - lambda function or method
            key_extractor: lambda function or method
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


class Heap(np.ndarray):
    def __new__(cls, input_array, dtype=np.int32, preallocate=None, priority='max', key_extractor=lambda x: x, **kwargs):
        obj = super(Heap, cls).__new__(cls, preallocate or len(input_array), dtype=np.object_, **kwargs)
        return obj


    def __array_finalize__(self, obj):
        if obj is None: return
        self.heap_size = self.size
        self.cmp_func = getattr(obj, 'cmp_func', len(obj))
        self.key_extractor = getattr(obj, 'key_extractor', len(obj))
    def __init__(self, input_array, priority='max', key_extractor=lambda x: x, **kwargs):
        '''
        Construct a heap starting from an array of objects.

        Parameters
        ----------
        input_array : sequence of objects
        priority : str or function
            Defines the priority method or the function used to compare the elements. Priority can be:
                - 'max': the root of the heap is the max value (in natural order)
                - 'min': the root of the heap is the min value (in natural order)
                - lambda function or method
        key_extractor: lambda function or method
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
        self[:len(input_array)] = input_array
        for i in range((self.heap_size - 1) >> 1, -1, -1):  # start from the last node with at least one child
            self.heapify(i)

    def __str__(self):
        return super(Heap, self[:self.heap_size]).__str__()

    def __repr__(self):
        return super(Heap, self[:self.heap_size]).__repr__()

    def __setitem__(self, key, value):
        if sys._getframe(1).f_code.co_name == '__build_heap' or sys._getframe(1).f_code.co_name == '__new__':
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

        

    def __getitem__(self, item):
        if type(item) is int and item >= self.heap_size:
            raise IndexError(f"the heap has only {self.heap_size} elements")

        return super().__getitem__(item)

    def __parent(self, i):
        return (i - 1) >> 1   # floor(i/2)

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


    def pop(self):
        if self.heap_size <= 0:
            raise Exception('heap underflow')
        first = self[0]
        self[0] = self[self.heap_size - 1]
        self.heap_size -= 1
        self.heapify(0)
        return first

    def put(self, value):
        if self.heap_size == self.size:
            self.__resize()
        super(Heap, self).__setitem__(self.heap_size, value)
        self.heapify(self.heap_size)
        self.heap_size += 1

    def __resize(self):
        super(Heap, self).resize(self.size+1, refcheck=False)



    def sort(self):
        copy = Heap(np.array(self.__array__()), priority=self.cmp_func, key_extractor=self.key_extractor)
        sorted_array = np.empty(self.heap_size, dtype=self.dtype)
        for i in range(len(copy)):
            sorted_array[i] = copy.pop()
        return sorted_array


    def __iter__(self):
        self.x = self.sort()
        x = self.x
        for k in x:
            yield k
        # return self

    # def __next__(self):

def prova(obj):
    obj = Heap(obj, preallocate=2*obj.size, priority=obj.cmp_func, key_extractor=obj.key_extractor)

if __name__ == '__main__':

    ### Ex 1 - simple heap of integers ###
    heap = Heap([2, 8, 14, 4, 7, 1, 16, 9, 10, 3], priority='max')

    ### Ex 2 - heap of strings sorted by length ###
    func = lambda x, y: len(x) > len(y)
    heap = Heap(['a', 'asddasd', 'csa', 'e', 'asd', 'ra', 'cadfsa', 'ca', 'cswa', 'csaas'], priority=func)

    print(heap.sort())
    heap2 = heap[:4]

    heap.put('astr')

    ### Ex 3 - heap of Patients with priority ###
    class Patient:
        def __init__(self, name, priority):
            self.name = name
            self.priority = priority

    names = ["Jhon", "James", "Sophie", "Micheal", "Jane"]
    patients = [Patient(name, np.random.randint(0,10)) for name in names]
    patients_queue = Heap(patients, key_extractor=lambda p: p.priority)

    for p in patients_queue:
        print(f"Serving patient {p.name} with priority {p.priority}")


    ### Ex 4 - heap of dates with priority 'min' (sorted from the oldest to the most recent) ###
    def random_dates(start, end, n=10):

        start_u = start.value // 10 ** 9
        end_u = end.value // 10 ** 9

        return pd.to_datetime(np.random.randint(start_u, end_u, n), unit='s')


    start = pd.to_datetime('2015-01-01')
    end = pd.to_datetime('2018-01-01')
    dates = random_dates(start, end)

    dates_queue = Heap(dates, priority='min')
    for date in dates_queue:
        print(date)
