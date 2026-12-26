# Print an array of the elements that do not sum to n = 3
# Four integers x,y,z and n, each on a separate line.
# where n is the sum of 3 
# we have to Print an array of the elements that do not sum to n = 3

list = [1,2,3]
empty_list = []
x = int(input("Enter x :"))
y = int(input("Enter y :"))
z = int(input("Enter z :"))
n = 3
for i in range(x+1):
    for j in range(y+1):
        for k in range(z+1):
            if i + j + k != n:
                empty_list.append([i,j,k])

print(empty_list)