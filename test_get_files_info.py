from functions.get_files_info import get_files_info

def test_get_files_info(working_directory, directory):
    result = get_files_info(working_directory, directory)
    output_text = "Result for "
    if directory == ".":
        output_text += "current"
    else:
        output_text += f"'{directory}'"
    output_text += " directory:\n"
    output_text += result
    return output_text


def main():
    print(test_get_files_info("calculator", "."))
    print(test_get_files_info("calculator", "pkg"))
    print(test_get_files_info("calculator", "/bin"))
    print(test_get_files_info("calculator", "../"))

if __name__ == "__main__":
    main()
