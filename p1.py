class MyRange:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self._current = start

    def __iter__(self):
        # Reset current so iterator can be reused
        self._current = self.start
        return self

    def __next__(self):
        if self._current >= self.end:
            raise StopIteration
        val = self._current
        self._current += 1
        return val
if __name__ == "__main__":
    print("First iteration:")
    for i in MyRange(3, 8):
        print(i, end=" ")
    print("\nSecond iteration (reusing):")
    for i in MyRange(3, 8):
        print(i, end=" ")
