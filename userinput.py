import os
folder_name = input("Enter the name of the directory: ")
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"Directory '{folder_name}' created successfully!")
else:
    print(f"Directory '{folder_name}' already exists.")