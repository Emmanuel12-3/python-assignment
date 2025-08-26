try:
    file = input("input the file name")
    filename= open(file,"r")
    content = filename.read()
    modified_content = content.upper()
    new_file = open("modified_file","w")
    new_file = new_file.write(modified_content)
except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("file not readable")
