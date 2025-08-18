import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    if os.path.abspath(directory) not in working_directory:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(directory):
        return f'Error: "{directory}" is not a directory'
    
    files_info = ""
    try:
        for name in os.listdir(directory):
            size = os.path.getsize(name)
            dorf = os.path.isdir(name)
            file_info = f"- {name}: file_size={size} bytes, is_dir={dorf}"
            files_info = files_info.join("\n", file_info)
            return files_info
    except:
        return f"Error: Not a file or directory. Could you be trying to look at a hidden file or directory?"
    # files_info = "\n".join(map(lambda name: f"- {name}: {map(lambda size: f"file_size={size} bytes, {map(lambda dorf: f"is_dir={dorf}", os.path.isdir(name))}", os.path.getsize(name))}", os.listdir(directory)))
    # # f"- {file_name}: file_size={size} bytes, is_dir={dorf}"
    return files_info