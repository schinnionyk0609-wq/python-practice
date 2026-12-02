total_saving = 0

for i in range(1,8):
    Saving_money=int(input("Enter the money  of Day:"))
    total_savings = Saving_money + total_saving
    total_saving += Saving_money

print("Total Saving after seven days:",total_saving)