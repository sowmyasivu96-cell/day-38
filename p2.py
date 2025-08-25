class ReverseString:
    def __init__(self, text):
        if not text:
            raise ValueError("❌ Input string cannot be empty.")
        self.text = text
        self._index = len(text) - 1

    def __iter__(self):
        # reset index to reuse iterator
        self._index = len(self.text) - 1
        return self

    def __next__(self):
        if self._index < 0:
            raise StopIteration
        char = self.text[self._index]
        self._index -= 1
        return char
if __name__ == "__main__":
    user_input = input("Enter a string to reverse: ")

    try:
        rev_iter = ReverseString(user_input)
        print("Reversed characters:")
        for c in rev_iter:
            print(c, end="")
        print()
    except ValueError as ve:
        print(ve)
