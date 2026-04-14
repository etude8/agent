from functions.run_python_file import run_python_file


def print_test(directory, target, args=None):
    print(f"Result for '{target}' file:")
    print(run_python_file(directory, target, args))


def main():
    print_test("calculator", "main.py")
    print_test("calculator", "main.py", ["3 + 5"])
    print_test("calculator", "tests.py")
    print_test("calculator", "../main.py")
    print_test("calculator", "nonexistent.py")
    print_test("calculator", "lorem.txt")


if __name__ == "__main__":
    main()
