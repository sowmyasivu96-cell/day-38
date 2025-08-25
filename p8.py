class Fibonacci:
    def __init__(self, n):
        self.n = n          # total numbers to generate
        self.count = 0      # counter for numbers generated
        self.a, self.b = 0, 1  # first two Fibonacci numbers

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        if self.count == 0:
            self.count += 1
            return 0
        elif self.count == 1:
            self.count += 1
            return 1
        else:
            self.a, self.b = self.b, self.a + self.b
            self.count += 1
            return self.a
if __name__ == "__main__":
    n = int(input("Enter how many Fibonacci numbers to generate: "))
    fib_iter = Fibonacci(n)

    print("Fibonacci sequence using for loop:")
    for num in fib_iter:
        print(num, end=" ")
    print()
    print("Fibonacci sequence using manual next():")
    fib_iter = Fibonacci(n)
    try:
        while True:
            print(next(fib_iter), end=" ")
    except StopIteration:
        print("\n✅ End of Fibonacci sequence")
