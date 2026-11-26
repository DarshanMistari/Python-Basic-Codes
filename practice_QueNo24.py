"""
For create Same pattern using nested for loop
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
"""

num = int(input("Enter a Number of line :"))

for i in range(5,0,-1):
    for j in range(1 ,i+1):
        print(j, end=" ")
    print()

