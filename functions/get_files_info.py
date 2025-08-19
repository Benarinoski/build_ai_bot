import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        # print("not allowed")
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        # print("not dir")
        return f'Error: "{directory}" is not a directory'


    
    files_info = []
    try:
        for name in os.listdir(os.path.abspath(full_path)):
            file_path = os.path.join(full_path, name)
            size = os.path.getsize(file_path)
            dorf = os.path.isdir(file_path)
            # print(name, size, dorf)
            file_info = f"- {name}: file_size={size} bytes, is_dir={dorf}"
            files_info.append(file_info)
            # print(size)
            # return files_info
        return "\n".join(files_info)
    except:
        # print("error")
        return f"Error: Not a file or directory."

    # try:
    #     # files_info = "\n".join(list(map(lambda name: f"- {name}: {map(lambda size: f"file_size={size} bytes, {map(lambda dorf: f"is_dir={dorf}", os.path.isdir(os.path.join(full_path, name)))}", os.path.getsize(os.path.join(full_path, name)))}", os.listdir(os.path.abspath(full_path)))))
        
    #     # Mapped fuction above into one line.
    #     files_info = "\n".join(list(map(lambda name: f"- {name}: file_size={os.path.getsize(os.path.join(full_path, name))} bytes, is_dir={os.path.isdir(os.path.join(full_path, name))}", os.listdir(os.path.abspath(full_path)))))
        
    #     # print("running try")
    #     return files_info
    # except:
    #     # print("running exeption")
    #     return f"Error: Not a file or directory."

    # # f"- {file_name}: file_size={size} bytes, is_dir={dorf}"
    # return files_info