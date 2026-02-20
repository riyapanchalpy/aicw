import os
p = os.getcwd()
print(p)
if not os.path.exists("TempDir"):
    os.mkdir("TempDir")
os.chdir('c:/')
print(os.getcwd())
