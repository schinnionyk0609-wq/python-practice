n= int(input())
students=[]

for i in range(n):
    name = input()
    score = float(input())
    
    student=[name,score]
    students.append(student)
print("Students: ",students)
        
        
scores=[]
for student in students:
    scores.append(student[1])
print("Scores: ",scores) 

lowest=min(scores)
print("Lowest: ",lowest)    
    
second_scores=[]
for score in scores:
    if score>lowest:
        second_scores.append(score)
print("Second scores:",second_scores)    
    
second_lowest=min(second_scores)
print("Second lowest:",second_lowest)

names=[]
for student in students:
    if student[1]==second_lowest:
        names.append(student[0])
print("Names:",names)

names.sort()
for name in names:
    print(name)