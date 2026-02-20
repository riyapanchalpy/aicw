rows = int(input("enter the number of rows: "))
for i in range(1,rows + 1):
    for space in range(rows - 1):
        print("",end="")
    for stars in range(i):
        print("*",end='')

    print()