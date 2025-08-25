class CartIterator:
    def __init__(self, cart_items):
        if not cart_items:  # Handle empty cart
            raise ValueError("Cart is empty. Please add items before fetching.")
        self.cart_items = cart_items
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.cart_items):
            raise StopIteration
        item = self.cart_items[self.index]
        self.index += 1
        return item
if __name__ == "__main__":
    try:
        # Simulate user cart
        cart = ["Laptop", "Mouse", "Keyboard", "Headphones"]

        # Create cart iterator
        cart_iter = CartIterator(cart)

        print("Fetching cart items one by one:")

        for item in cart_iter:
            print(f"- {item}")

    except ValueError as ve:
        print(f"Error: {ve}")
