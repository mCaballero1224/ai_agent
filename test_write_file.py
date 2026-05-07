from functions.write_file import write_file

def with_label(test_func):
    def wrapper(working_dir, file_path, content):
        print(f"Result for '{file_path}':")
        result = test_func(working_dir, file_path, content)
        print(result)
        print()
        return result

    return wrapper

@with_label
def run_test(working_dir, file_path, content):
    return write_file(working_dir, file_path, content)

def main():
    test_cases = [
        ["calculator", "lorem.txt", "wait, this isn't lorem ipsum"],
        ["calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
        ["calculator", "/tmp/temp.txt", "this should not be allowed"],
    ]

    for working_dir, file_path, content in test_cases:
        run_test(working_dir, file_path, content)

if __name__ == "__main__":
    main()
