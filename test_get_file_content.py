from functions.get_file_content import get_file_content

def with_label(test_func):
    def wrapper(working_dir, file_path):
        print(f"Result for '{file_path}':")
        result = test_func(working_dir, file_path)
        print(result)
        print()
        return result

    return wrapper

@with_label
def run_test(working_dir, file_path):
    return get_file_content(working_dir, file_path)

def main():
    test_cases = [
        ["calculator", "main.py"],
        ["calculator", "lorem.txt"],
        ["calculator", "pkg/calculator.py"],
        ["calculator", "/bin/cat"],
        ["calculator", "pkg/does_not_exist.py"],
    ]

    for working_dir, file_path in test_cases:
        run_test(working_dir, file_path)

if __name__ == "__main__":
    main()
