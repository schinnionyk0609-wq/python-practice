TPA=int(input("Enter the Total Purchase Amount:"))
print("Total Purchase Amount:",TPA)

if TPA<1000:
    print("No discount is apply")
elif TPA<=4999:
    discount=((TPA*10)/100)
    print("Applying 10% discount")
else:
    discount=((TPA*20)/100)
    print("Applying 20% discount")
total_amount=round(TPA-discount)

print("Amount to be Paid:",total_amount)
