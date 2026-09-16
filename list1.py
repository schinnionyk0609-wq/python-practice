numbers=[1,3,5,7,9,11]
length=len(numbers)
# Sum=sum(number)
# print("Sum =" ,Sum)


sum=0
for number in numbers:
    sum+=number
print("Sum =" ,sum)

avg=sum/length
print("Average =" ,avg)