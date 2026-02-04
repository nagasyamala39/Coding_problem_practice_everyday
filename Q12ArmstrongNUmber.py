#Armstrong number
num=int(input("enter a number"))
temp=num
sum=0
digits=len(str(num))
while(num>0):
    digit=num%10
    arm=digit**digits
    sum=sum+arm
    num= num//10
if(sum==temp):
    print(temp,"is arm Strong number")
else:
    print(temp,"is Not a armstrong number")
