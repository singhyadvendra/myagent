from functions.run_python_file import run_python_file


def main():
    # Test 1: Run main.py without arguments (should show usage)
    print("Test 1: Run main.py without arguments")
    print(run_python_file("calculator", "main.py"))
    print()

    # Test 2: Run main.py with calculation
    print("Test 2: Run main.py with calculation '3 + 5'")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    # Test 3: Run tests.py
    print("Test 3: Run tests.py")
    print(run_python_file("calculator", "tests.py"))
    print()

    # Test 4: Try to run file outside working directory
    print("Test 4: Try to run ../main.py (outside working directory)")
    print(run_python_file("calculator", "../main.py"))
    print()

    # Test 5: Try to run non-existent file
    print("Test 5: Try to run nonexistent.py")
    print(run_python_file("calculator", "nonexistent.py"))
    print()

    # Test 6: Try to run non-Python file
    print("Test 6: Try to run lorem.txt (not a Python file)")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    main()