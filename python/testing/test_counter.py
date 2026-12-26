import unittest

import pytest

from .dummy import Counter

# class MyTestCase(unittest.TestCase):
#
#     def setup(self):
#         self.counter = Counter()
#
#     def test_str(self):
#         self.assertEqual(self.counter.__str__(), '0')
#         self.counter.increment()
#         self.assertEqual(self.counter.__str__(), '1')
#         self.counter.decrement()
#         self.assertEqual(self.counter.__str__(), '0')
#         self.counter.reset()

    # def test_increment(self):
    #     self.counter.increment()
    #     self.counter.increment()
    #
    #     self.assertEqual(int(self.counter), 2)  # add assertion here
    #     self.counter.reset()
    #
    # def test_decrease(self):
    #     self.counter.decrement()
    #     self.counter.decrement()
    #
    #     self.assertEqual(int(self.counter), -2)  # add assertion here
    #     self.counter.reset()


@pytest.fixture
def counter():
    return Counter()

def test_add_one(counter):
    counter.increment()
    assert counter()  == 1

if __name__ == '__main__':
    unittest.main()
