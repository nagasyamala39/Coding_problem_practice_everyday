#Reverse of a number
number=int(input("enter a number"))
while(0<number):
    rev=number%10
    print(rev,end="")
    number=number//10
#mainly write
num=int(input("enter a number"))
reverse=0
while(0<num):
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
print("Reverse id",reverse)
    
