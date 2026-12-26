from multiprocessing import Pool
import time

def cube(number):
    return number ** 3


if __name__ == "__main__":

    numbers = range(1000)

    start1 = time.time()
    pool = Pool()

    for i in range(10000):
        res = pool.map(cube, numbers)
        # print(res)

    end1=  time.time()
    print("fine")
    start2 = time.time()

    for i in range(10000):
        res = list(map(lambda x: x**3, numbers))
        # print(res)

    end2 = time.time()

    print(f"Pool: {end1-start1}s")
    print(f"Normal: {end2 - start2}s")