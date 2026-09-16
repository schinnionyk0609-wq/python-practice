Number1=int(input("enter the number1:"))
Number2=int(input("enter the number2:"))
operation=input("enter the operation:")

if(operation=="+"):
    print("Sum:",Number1+Number2)
elif(operation=="-"):
    print("Difference:",Number1-Number2)
elif(operation=="*"):
    print("Product:",Number1*Number2)
elif(operation=="/"):
    print("Quotient:",Number1/Number2)
else:
    print("Choose from +,-,* or /")

