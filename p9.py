class LazySquares:
    def __init__(self, numbers):
        if not numbers:  # Handle empty list
            raise ValueError("Input list cannot be empty")
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.numbers):
            raise StopIteration
        value = self.numbers[self.index]
        self.index += 1
        return value ** 2
if __name__ == "__main__":
    try:
        # Accept input from user
        user_input = input("Enter numbers separated by space: ").strip()
        
        if not user_input:
            raise ValueError("No numbers entered!")
        
        numbers = list(map(int, user_input.split()))
        
        # Create iterator
        lazy_squares = LazySquares(numbers)
        
        print("Squares generated lazily:")
        for sq in lazy_squares:
            print(sq, end=" ")

    except ValueError as ve:
        print(f"Error: {ve}")
