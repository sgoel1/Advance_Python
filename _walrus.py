numbers = [1,2,3,4,5]
doubled = []
for num in numbers:
    result = num * 2
    if result > 5:
        doubled.append(result)


for num in numbers:
    if (result := num * 2) > 5:
        doubled.append(result)

print(doubled)