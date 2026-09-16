numbers=[[1,3,5],[2,4,6],[1,2,3]]
total=0

for row in numbers:
    sum=0
    for element in row:
        sum+=element
        total+=element
    print(sum)
print(total)