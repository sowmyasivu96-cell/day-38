def read_file_lines(file_path):
    try:
        with open(file_path, "r") as f:
            file_iter = iter(f)  # create iterator from file object

            while True:
                try:
                    line = next(file_iter)  # get next line
                    line = line.strip()
                    if line:  # print only non-empty lines
                        print(line)
                except StopIteration:
                    break  # end of file

    except FileNotFoundError:
        print(f"❌ File '{file_path}' not found.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
if __name__ == "__main__":
    filename = input("Enter file path: ")
    read_file_lines(filename)
