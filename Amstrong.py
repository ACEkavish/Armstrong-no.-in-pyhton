a=int(input("Enter the number to check if it is an Armstrong number: "))
sum=0
i=0
for i in range(1,a):
    if(a%i==0):
        sum=sum+i
if(sum==a):
    print(a,"is an Armstrong number")
else:
    print(a,"is not an Armstrong number")