#Taking no of subjets and total study hours based on that calculaye total hours and give the message for student
No_of_Subject=int(input("enter the NO.of Subject:"))
Total=0
for i in range(1,No_of_Subject+1,1):
    sub=input("enter the subject name:")
    study_hour=int(input("enter the hours of studied:"))
    Total+=study_hour

print("Total Study Hours:",Total)

if(Total>=2):
    print("Good! Keep Learning")
else:
    print("Consistency matters more then hours of Study")