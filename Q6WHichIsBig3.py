#greatest of three numbers
a=int(input("enter first number"))
b=int(input("enter second number"))
c=int(input("enter third number"))
if(a>b and a>c):
    print("first Num is Big",a)
elif(b>a and b>c):
    print("second is big",b)
else:
    print("Third num is big",c)
    
