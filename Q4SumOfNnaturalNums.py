#Sum of N natural numbers
#sum of the numbers in a given range
#greatest of two numbers
sum=0
n=int(input("enter n value"))
for i in range(1,n+1):
    print("eneter ",i,"value")
    i=int(input())
    #print("enter number")
    sum=sum+i
print("Sum of", n,"natural numbers is",sum)
