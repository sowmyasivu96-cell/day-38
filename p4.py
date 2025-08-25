class EvenIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self._index = 0

    def __iter__(self):
        self._index = 0  # reset for reuse
        return self

    def __next__(self):
        while self._index < len(self.numbers):
            num = self.numbers[self._index]
            self._index += 1
            if num % 2 == 0:
                return num
        raise StopIteration
class OddIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self._index = 0

    def __iter__(self):
        self._index = 0  # reset for reuse
        return self

    def __next__(self):
        while self._index < len(self.numbers):
            num = self.numbers[self._index]
            self._index += 1
            if num % 2 != 0:
                return num
        raise StopIteration
if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    print("Even Numbers:")
    for e in EvenIterator(numbers):
        print(e, end=" ")
    print("\nOdd Numbers:")
    for o in OddIterator(numbers):
        print(o, end=" ")
