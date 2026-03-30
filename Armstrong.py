n=int(input("enter a number"))
temp=n
sum=0
while n>0:
    digit=n%10
    sum=sum+digit**3
    n=n//10
print(sum)    
    
if (temp==sum):
    print(temp,"is armstrong")
else:
    print(temp,"is not armstrong")
