import os

def get_files_info(working_directory, directory="."):
    # Get absolute paths
    working_dir_abs = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, directory))

    # Security check: ensure full_path is within working_directory
    if not (full_path == working_dir_abs or full_path.startswith(working_dir_abs + os.sep)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    # Check if it's a directory
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    # List contents and return as string
    contents = os.listdir(full_path)
    return "- " + "\n".join(contents) if contents else "(empty directory)"

print(get_files_info(os.getcwd(), "."))



