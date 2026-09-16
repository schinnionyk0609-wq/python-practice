#Keep accepting numbers until we wish to stop and get the speific value we want
while True:
    num=int(input('enter the number:'))
    if(num==0):
        break
    elif(num<0):
        continue
    else:
        print(num*num)