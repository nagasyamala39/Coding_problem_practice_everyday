#Sum of digits of a number
n=int(input("enetr a number"))
sum=0
while(0<n):
    digit=n%10
    sum=sum+digit
    n=n//10
print("The Sum is",sum)
