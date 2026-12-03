rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

table = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = input(f"Enter value for row {i+1}, column {j+1}: ")
        row.append(value)
    table.append(row)

print("\nTable:")
for row in table:
    print(" | ".join(row))
    print("-" * (cols * 10))