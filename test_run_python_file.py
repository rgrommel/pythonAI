import os
from functions.run_python_file import run_python_file

def test_run_python_file(working_directory, file, args=None):
    file_path = os.path.normpath(os.path.join(working_directory, file))
    result = run_python_file(working_directory, file, args )
    output_text = f"Result for {file_path}"
    if args != None:
        output_text += f" with args {args}"
    output_text += "\n"
    output_text += result
    return output_text


def main():
    print(test_run_python_file("calculator", "main.py"))
    print(test_run_python_file("calculator", "main.py", ["3 + 5"]))
    print(test_run_python_file("calculator", "tests.py"))
    print(test_run_python_file("calculator", "../main.py"))
    print(test_run_python_file("calculator", "nonexistent.py"))
    print(test_run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()
