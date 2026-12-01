def display_chars( file_pat, num_chars):
    with open(file_pat, 'r') as f:
        data = file.read(num_chars)
        print(data)

def display_lines(file_path):
    with open(file_path, 'r') as f:
        data = f.readlines()
        print(data)

def display_text(file_patch):
    with open(file_patch, 'r') as f:
        data = f.readlines()
        print(data)

def run_task(file_path):
    display_chars(file_path 5)
    display_lines(file_path)
    display_lines(file_path)


