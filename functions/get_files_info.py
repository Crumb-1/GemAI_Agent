import os

def get_files_info(working_directory, directory="."):
    try:
        # Resolve absolute paths
        working_dir_abs = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, directory))

        # Validate that full_path is within working_directory
        if not (full_path == working_dir_abs or full_path.startswith(working_dir_abs + os.sep)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if full_path is a directory
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        # Try to list contents
        contents = os.listdir(full_path)
        if not contents:
            return "(empty directory)"

        # Collect info
        info_lines = []
        for item in contents:
            item_path = os.path.join(full_path, item)
            is_dir = os.path.isdir(item_path)
            try:
                size = os.path.getsize(item_path)
            except OSError:
                size = 0
            info_lines.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(info_lines)

    except Exception as e:
        return f"Error: {str(e)}"
