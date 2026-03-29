import os

def get_files_info(working_directory, directory="."):
    try: 
        workdir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(workdir_abspath, directory))

        if os.path.commonpath([target_dir, workdir_abspath]) != workdir_abspath:
            return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"

        if not os.path.isdir(target_dir):
            return f"Error: \"{directory}\" is not a directory"

        return "\n".join(map(
            lambda file: process_file(
                os.path.join(target_dir, file)),
                os.listdir(target_dir)
            ))
    except Exception as e:
        return f"Error listing files: {e}"

def process_file(file):
    file_name = file.split('/')[-1]
    file_size = os.path.getsize(file)
    is_dir = os.path.isdir(file)
    return f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}"
