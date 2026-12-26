class Counter:

    def __init__(self, step = 1):
        self.cnt = 0
        self.step = step

    def increment(self):
        self.cnt += self.step

    def decrement(self):
        self.cnt -= self.step

    def __str__(self):
        return str(self.cnt)

    def __repr__(self):
        return str(self.cnt)

    def __call__(self, *args, **kwargs):
        return self.cnt

    def reset(self):
        self.counter = 0

if __name__ == '__main__':
    cnt = Counter()
