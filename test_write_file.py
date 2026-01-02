import os
from functions.write_file import write_file

def test_write_file(working_directory, file, content):
    file_path = os.path.normpath(os.path.join(working_directory, file))
    result = write_file(working_directory, file, content)
    output_text = f"Result for {file_path}\n"
    output_text += result
    return output_text


def main():
    print(test_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(test_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(test_write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    main()
