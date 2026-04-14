from functions.get_file_content import get_file_content


def print_test(directory, target):
    if target == ".":
        print(f"Result for current file:")
    else:
        print(f"Result for '{target}' file:")
    res = get_file_content(directory, target)
    print(f"Characters read: {len(res)}")
    print(res)


def main():
    print_test("calculator", "main.py")
    print_test("calculator", "pkg/calculator.py")
    print_test("calculator", "/bin/cat")
    print_test("calculator", "pkg/does_not_exist.py")


if __name__ == "__main__":
    main()
