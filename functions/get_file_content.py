import os
from functions.config import MAX_FILE_CHARACTERS

def get_file_content(working_directory, file_path):
    try:
        # Resolve absolute paths
        working_dir_abs = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Validate that full_path is within working_directory
        if not (full_path == working_dir_abs or full_path.startswith(working_dir_abs + os.sep)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if full_path is a file
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file content
        with open(full_path, 'r', encoding='utf-8') as file:
            content = file.read(MAX_FILE_CHARACTERS +1)

        # Truncate if necessary
        if len(content) > MAX_FILE_CHARACTERS:
            truncated_msg = f'\n\n[...File "{file_path}" truncated at {MAX_FILE_CHARACTERS} characters]'
            content = content + truncated_msg

        return content

    except Exception as e:
        return f"Error: {str(e)}"