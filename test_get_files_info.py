from functions.get_files_info import get_files_info


def print_test(directory, target):
    if target == ".":
        print(f"Result for current directory:")
    else:
        print(f"Result for '{target}' directory:")
    print(get_files_info(directory, target))


def main():
    print_test("calculator", ".")
    print_test("calculator", "pkg")
    print_test("calculator", "/bin")
    print_test("calculator", "../")


if __name__ == "__main__":
    main()
