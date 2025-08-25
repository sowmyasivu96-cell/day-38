class NewsPaginator:
    def __init__(self, headlines, page_size=3):
        if not headlines:
            raise ValueError("❌ Headlines list cannot be empty.")
        self.headlines = headlines
        self.page_size = page_size
        self.total_pages = (len(headlines) + page_size - 1) // page_size
        self.current_page = 0

    def __iter__(self):
        self.current_page = 0  # reset iterator
        return self

    def __next__(self):
        if self.current_page >= self.total_pages:
            raise StopIteration
        start = self.current_page * self.page_size
        end = start + self.page_size
        page_items = self.headlines[start:end]
        self.current_page += 1
        return page_items

    def prev_page(self):
        if self.current_page <= 1:
            print("⚠️ Already at the first page.")
            return self.headlines[0:self.page_size]
        self.current_page -= 2  # go back one page
        return self.__next__()
if __name__ == "__main__":
    headlines = [
        "News 1: Market rises",
        "News 2: Weather alert",
        "News 3: Sports update",
        "News 4: Election results",
        "News 5: New tech launch",
        "News 6: Health tips",
        "News 7: Travel advisory"
    ]

    paginator = NewsPaginator(headlines)
    iterator = iter(paginator)

    while True:
        try:
            page = next(iterator)
            print("\n--- Headlines Page ---")
            for h in page:
                print(h)
        except StopIteration:
            print("\n✅ End of headlines.")
            break

        action = input("Enter 'n' for next, 'p' for previous, 'q' to quit: ").lower()
        if action == 'q':
            break
        elif action == 'p':
            prev_page = paginator.prev_page()
            print("\n--- Headlines Page ---")
            for h in prev_page:
                print(h)
        # 'n' continues automatically via next()
