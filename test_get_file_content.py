import os
from functions.get_file_content import get_file_content

def test_get_file_content(working_directory, file):
    file_path = os.path.normpath(os.path.join(working_directory, file))
    result = get_file_content(working_directory, file)
    output_text = f"Result for {file_path}\n"
    output_text += result
    return output_text


def main():
    print(test_get_file_content("calculator", "main.py"))
    print(test_get_file_content("calculator", "pkg/calculator.py"))
    print(test_get_file_content("calculator", "/bin/cat"))
    print(test_get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()
