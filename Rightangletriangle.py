#Take input
print("Half Pyramid Pattern of Stars (*):")
n = int(input("enter the numbers of rows: "))
#outer loop to handle numbers of rows
for i in range(n):
    #inner loop to handle number of columns
    for j in range(i+1):
        #display result
        print("* ", end="")
    print()