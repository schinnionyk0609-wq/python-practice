total_unit = float(input("Enter the Total units Consumption:"))

if(total_unit<=100):
    total_amount=total_unit*2
elif(total_unit<=200):
    total_amount=(100*2)+((total_unit-100)*3)
elif(total_unit>200):
    total_amount=(100*2)+(100*3)+((total_unit-200)*5)
print("Total Amount:",total_amount)
