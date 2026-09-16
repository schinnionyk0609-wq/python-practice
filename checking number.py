#Check the entered number is negative,positive or zero
num=int(input("enter the number:"))

if(num>0):
    print("positive")

    if(num%2==0):
        print("even")
    else:
        print("odd")
elif(num<0):
    print("negative")
else:
    print("zero")