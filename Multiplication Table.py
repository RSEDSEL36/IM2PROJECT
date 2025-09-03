#Get number of rows and columns
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
#This part will serve as my input for the rows and columns


#Creating the multiplication table
array = []
for i in range(1, rows + 1):
    row = []
    for j in range(1, cols + 1):
        row.append(i * j)
    array.append(row)

#Display the multiplication table prior to the input
print("\nMultiplication Table:")
for row in array:
    for val in row:
        print(val, end="\t")
    print()

#Search for a number that is being input 
search_num = int(input("\nEnter a number to search: "))

found = False
for i in range(rows):
    for j in range(cols):
        if array[i][j] == search_num:
            print(f"Number {search_num} found at Row {i+1}, Column {j+1}")
            found = True

if not found:
    print(f"Number {search_num} not found in the table.")
