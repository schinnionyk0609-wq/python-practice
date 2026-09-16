#Personal info of employee
name=input("enter the name:")
age=int(input("enter the age:"))
address=input("enter the address:")
info=f'{name} is a employee of company age is {age} and Address is{address}'
print(info)

#print details of employee
year_of_experience=int(input("enter the year of experience:"))
Position=input("enter the position in company:")
Salary=int(input("enter the salary:"))
details=f'Working_as: {Position} | Gain_experience_of: {year_of_experience} | . Salary_is: {Salary}'
print(details)

#employee code will be fixed format of 'dev-2026-jd-001'
Code=input("enter the employee code:")
department=Code[0:3]
year=Code[4:8]
initials=Code[9:11]
serial=Code[-3:]
data=f'dept.: {department} | Year: {year} | Initials: {initials} | Serial: {serial}'
print(data)
