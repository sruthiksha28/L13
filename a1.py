print("right angled tringle of stars(*):")
n = int(input("enter number of rows you want:"))

for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()