from functions.write_file import write_file


def print_test(directory, target, content):
    print(f"Result for '{target}' file:")
    print(write_file(directory, target, content))


def main():
    print_test("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print_test("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print_test("calculator", "/tmp/temp.txt", "this should not be allowed")


if __name__ == "__main__":
    main()
