from functions.get_files_info import get_files_info

def with_label(test_func):
    def wrapper(working_dir, directory):
        label = "current directory" if directory == "." else f"'{directory}' directory"
        print(f"Result for {label}:")
        result = test_func(working_dir, directory)
        print(result)
        print()
        return result

    return wrapper

@with_label
def run_test(working_dir, directory):
    return get_files_info(working_dir, directory)

def main():
    test_cases = [
        ["calculator", "."],
        ["calculator", "pkg"],
        ["calculator", "/bin"],
        ["calculator", "../"],
    ]

    for working_dir, directory in test_cases:
        run_test(working_dir, directory)

if __name__ == "__main__":
    main()
