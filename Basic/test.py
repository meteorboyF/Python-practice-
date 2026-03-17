items = ["pen", "pencil", "eraser", "scale"]
print(items)
temp = []
for i in range(len(items)-1, -1, -1):  # Start from last index to 0
    temp.append(items[i])
    print(temp)



reversed_items = temp
print(reversed_items)  # Expected Output: ['scale', 'eraser', 'pencil', 'pen']


print(reversed_items[::-1])